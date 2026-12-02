"""Recording boundaries for robot callbacks, with camera and robot calls mocked."""

import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import call, patch
from uuid import uuid4

os.environ.setdefault('OPENROUTER_API_KEY', 'offline-test-placeholder')
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src/pipeline'))
import run_loop as loop


class RunLoopRecordingTests(unittest.TestCase):
    def test_each_repeat_stops_on_callback_with_air_measurements(self):
        params = {'bath_temp': 16, 'stock_metadata': {'stock_mode': 'two_bottle'}}
        sample_names = [f'sample_run{run}' for run in range(5, 9)]
        owners = [str(uuid4()) for _ in sample_names]
        callback = dict(params, air_data=None, coupon_air_data={'temperature': '24.44'})
        protocol_log = ['Done']

        with (patch.object(loop, '_active_recording', None),
              patch.object(loop, 'recording_port', return_value='5000'),
              patch.object(loop, '_next_condition_directory', side_effect=map(Path, sample_names)),
              patch.object(loop, 'control_recording') as control,
              patch.object(loop.url, 'run_test', return_value=json.dumps({'status': 'accepted'})),
              patch.object(loop, '_run_pipeline_and_trigger_next') as process):
            for owner in owners:
                loop._submit_recorded_test(params, request_id=owner)
                loop._process_completed_experiment(callback, protocol_log)

            expected = []
            for owner, sample_name in zip(owners, sample_names):
                expected.extend([call('start', owner, sample_name=sample_name), call('stop', owner)])
            self.assertEqual(control.call_args_list, expected)
            self.assertEqual(process.call_args_list, [call(callback, protocol_log)] * 4)
            self.assertIsNone(loop._active_recording)

    def test_callback_with_missing_or_different_submitted_values_leaves_recording_active(self):
        owner = str(uuid4())
        active = (owner, {'bath_temp': 16})
        with (patch.object(loop, '_active_recording', active),
              patch.object(loop, 'control_recording') as control):
            loop._stop_experiment_recording(params={'air_data': None})
            loop._stop_experiment_recording(params={'bath_temp': 18, 'air_data': None})
            control.assert_not_called()
            self.assertEqual(loop._active_recording, active)
