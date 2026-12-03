import ast
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import Mock


PROTOCOL = Path(__file__).resolve().parents[1] / 'OT2_Server_2026-06-11' / 'protocol-multithreaded.py'


class RobotParameterTests(unittest.TestCase):
    def setUp(self):
        sandbox = self.enterContext(TemporaryDirectory())
        self.path = Path(sandbox) / 'robot.json'
        self.initial = {
            'coupons': 4,
            'rings': 3,
            'discard': 2,
            'tip_index': 12,
            'heater_well_index': 4,
            'opentrons_stand_status': 'empty',
            'camera_box_open': True,
        }
        self.write_file()
        self.arm = SimpleNamespace(coupons=4, rings=3, discards=2, camera_box_open=True)
        self.ot2 = SimpleNamespace(tip_index=12, heater_well_index=4)
        self.prompt = Mock(side_effect=AssertionError('Unexpected operator prompt'))
        self.namespace = dict(
            json=json, Path=Path, NamedTemporaryFile=NamedTemporaryFile,
            robot_parameters_path=self.path, last_saved_robot=self.initial.copy(),
            parametersLock=threading.Lock(), xArm=self.arm, opentrons=self.ot2,
            opentrons_stand_status='empty', input=self.prompt,
        )
        functions = {
            'current_robot_parameters', 'apply_robot_parameters', 'read_robot_parameters',
            'write_robot_parameters', 'save_parameters', 'confirm_robot_parameters',
        }
        self.tree = ast.parse(PROTOCOL.read_text(encoding='utf-8'))
        # Importing the full module initializes the connected robot.
        helpers = [node for node in self.tree.body
                   if isinstance(node, ast.FunctionDef) and node.name in functions]
        exec(compile(ast.Module(body=helpers, type_ignores=[]), str(PROTOCOL), 'exec'), self.namespace)
        self.output = self.enterContext(redirect_stdout(io.StringIO()))

    def write_file(self, **changes):
        self.path.write_text(json.dumps({**self.initial, **changes}), encoding='utf-8')

    def test_routine_save_refreshes_baseline_without_prompt(self):
        self.arm.coupons -= 1
        self.namespace['save_parameters']()
        state = self.namespace['read_robot_parameters']()
        self.assertEqual(state, {**self.initial, 'coupons': 3})
        self.assertEqual(self.namespace['last_saved_robot'], state)
        self.namespace['confirm_robot_parameters'](after_cleanup=True)
        self.prompt.assert_not_called()
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_mid_sample_save_preserves_edit_and_confirmation_keeps_used_tip(self):
        self.write_file(rings=9)
        self.ot2.tip_index = 13
        self.namespace['save_parameters']()
        self.assertEqual(self.namespace['read_robot_parameters'](), {**self.initial, 'rings': 9})
        self.assertEqual(self.arm.rings, 3)
        self.prompt.assert_not_called()

        self.prompt.side_effect = ['y']
        self.namespace['confirm_robot_parameters'](after_cleanup=True)
        self.assertEqual(self.arm.rings, 9)
        self.assertEqual(self.ot2.tip_index, 13)
        self.assertEqual(self.namespace['read_robot_parameters'](), {**self.initial, 'rings': 9, 'tip_index': 13})

    def test_no_reloads_file_and_requests_a_new_confirmation(self):
        self.write_file(discard=0)
        prompts = []

        def respond(message):
            prompts.append(message)
            if len(prompts) == 1:
                return 'n'
            if len(prompts) == 2:
                self.write_file(discard=1)
                return ''
            return 'Y'

        self.prompt.side_effect = respond
        self.namespace['confirm_robot_parameters'](after_cleanup=True)
        self.assertEqual(len(prompts), 3)
        self.assertIn('press Enter', prompts[1])
        self.assertEqual(self.arm.discards, 1)
        self.assertEqual(self.namespace['read_robot_parameters']()['discard'], 1)

    def test_edit_while_awaiting_yes_replaces_the_proposal(self):
        self.write_file(rings=9)

        def respond(_message):
            if self.prompt.call_count == 1:
                self.write_file(rings=8)
            return 'y'

        self.prompt.side_effect = respond
        self.namespace['confirm_robot_parameters'](after_cleanup=True)
        self.assertEqual(self.prompt.call_count, 2)
        self.assertIn('changed during confirmation', self.output.getvalue())
        self.assertEqual(self.arm.rings, 8)

    def test_partial_write_is_preserved_until_valid_file_is_confirmed(self):
        self.path.write_text('{', encoding='utf-8')
        self.namespace['save_parameters']()
        self.assertEqual(self.path.read_text(encoding='utf-8'), '{')
        self.prompt.assert_not_called()

        def respond(_message):
            if self.prompt.call_count == 1:
                self.write_file(coupons=9)
                return ''
            return 'y'

        self.prompt.side_effect = respond
        self.namespace['confirm_robot_parameters']()
        self.assertEqual(self.prompt.call_count, 2)
        self.assertEqual(self.arm.coupons, 9)

    def test_confirmation_is_before_motion_and_after_cleanup(self):
        run_test = next(node for node in self.tree.body
                        if isinstance(node, ast.FunctionDef) and node.name == 'run_test')
        body = [ast.unparse(node) for node in run_test.body]
        self.assertLess(body.index('confirm_robot_parameters()'), body.index('chiller_process.start()'))
        final_confirmation = body.index('confirm_robot_parameters(after_cleanup=True)')
        self.assertEqual(body[final_confirmation - 2:final_confirmation + 2], [
            "xArm.immigrate('middle')", 'armLock.release()',
            'confirm_robot_parameters(after_cleanup=True)', "print('Done')",
        ])
        self.assertTrue(body[final_confirmation + 2].startswith('url.start_processing('))
