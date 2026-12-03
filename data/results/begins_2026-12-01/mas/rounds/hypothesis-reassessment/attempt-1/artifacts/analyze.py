"""Read frozen original CSVs; write descriptive, film-level inquiry artifacts only."""
import argparse
import csv
import hashlib
import json
import math
import statistics as st
from collections import defaultdict
from pathlib import Path

FIELDS = ['mixing_temp', 'bath_temp', 'pullcast_speed', 'nitrogen',
          'coupon_to_bath_wait_time', 'nips_bath_wait_time', 'polymer_wt', 'additive_wt']
PROPS = ['Elastic Modulus Mean', 'Pore Fraction Mean', 'Thickness Mean',
         'Slope Plateau Mean', 'Slope Densification Mean', 'Creep Strain Mean',
         'Coupon Humidity Mean', 'Humidity Mean']
V2 = [25, 16, 15, True, 120, 1800, 17, 0]


def number(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def signature(row):
    return [str(row[k]).lower() == 'true' if k == 'nitrogen' else number(row[k]) for k in FIELDS]


def stats(rows):
    out = {'n_films': len(rows)}
    for k in PROPS:
        a = [v for r in rows if (v := number(r.get(k))) is not None]
        out[k] = {'n': len(a), 'mean': st.mean(a) if a else None,
                  'sample_sd': st.stdev(a) if len(a) > 1 else None,
                  'min': min(a) if a else None, 'max': max(a) if a else None}
    return out


def pearson(rows, x, y):
    a = [(number(r.get(x)), number(r.get(y))) for r in rows]
    a = [(x, y) for x, y in a if x is not None and y is not None]
    if len(a) < 3 or len({x for x, _ in a}) < 2 or len({y for _, y in a}) < 2:
        return {'n': len(a), 'r': None}
    return {'n': len(a), 'r': st.correlation([x for x, _ in a], [y for _, y in a])}


def write_csv(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', type=Path, required=True)
    ap.add_argument('--output', type=Path, default=Path(__file__).parent)
    args = ap.parse_args()
    root, out = args.source, args.output
    out.mkdir(parents=True, exist_ok=True)
    camp = root/'data/results/begins_2026-12-01'
    rows, reps, agg = (read(camp/f) for f in ['llm.csv', 'reps.csv', 'agg.csv'])
    assert len(rows) == 17 and len({r['name'] for r in rows}) == 17
    warm = read(root/'data/warm_start/polysulfone_polarclean.csv')
    assert len(warm) == 119
    films, mismatches = [], []
    for i, r in enumerate(rows, 1):
        name = r['name']
        params = json.loads((root/'data/raw'/name/'params.json').read_text())
        for k in FIELDS:
            assert signature(r)[FIELDS.index(k)] == signature(params)[FIELDS.index(k)], (name, k)
        ps = [p for p in reps if p['name'].split(' | rep ')[0] == name]
        passing = [p for p in ps if p['Good Fit'].lower() == 'true']
        pre = next((a for a in agg if a['name'] == name+'_preDiscard'), r)
        cv_pre = number(pre['CV Mean'])
        valid = [p for p in passing if number(p['Elastic Modulus']) is not None
                 and number(p['Elastic Modulus']) > 0 and number(p['Pore Fraction']) is not None
                 and 0 <= number(p['Pore Fraction']) <= 1]
        f = {'ordinal': i, 'name': name, 'saved_at': r['date'].replace('\n', ' '),
             'true_V2': signature(r) == V2,
             **{k: r[k] for k in FIELDS}, **{k: number(r.get(k)) for k in PROPS},
             'CV': number(r['CV Mean']), 'CV_pre_discard': cv_pre,
             'passing_positions': len(passing), 'positions': len(ps),
             'numeric_sensitivity': len(valid) >= 2 and cv_pre is not None and cv_pre <= .15,
             'toe_subtracted': r['Toe Subtracted'],
             'plateau_over_E': number(r['Slope Plateau Mean'])/number(r['Elastic Modulus Mean']),
             'densification_over_E': number(r['Slope Densification Mean'])/number(r['Elastic Modulus Mean']),
             'E_over_thickness': number(r['Elastic Modulus Mean'])/number(r['Thickness Mean']),
             'F_times_thickness': number(r['Pore Fraction Mean'])*number(r['Thickness Mean'])}
        for k in ['Elastic Modulus', 'Pore Fraction']:
            vals = [number(p[k]) for p in passing if number(p[k]) is not None]
            err = abs(st.mean(vals)-number(r[k+' Mean'])) if vals else None
            if err is not None and err > 1e-8:
                mismatches.append({'name': name, 'property': k, 'position_mean': st.mean(vals),
                                   'saved_film_mean': number(r[k+' Mean']), 'absolute_difference': err})
        films.append(f)
    assert films[8]['pullcast_speed'] == '20.0' and not films[8]['true_V2']
    early, late = films[:6], [f for f in films[6:] if f['true_V2']]
    groups = {'early_V2_six': early, 'early_V2_numeric_five': [f for f in early if f['numeric_sensitivity']],
              'late_V2_three': late, 'late_V2_numeric_only': [f for f in late if f['numeric_sensitivity']],
              'early_V2_no_toe': [f for f in early if f['toe_subtracted'] == 'False'],
              'late_V2_no_toe': [f for f in late if f['toe_subtracted'] == 'False']}
    summaries = {k: stats(v) for k, v in groups.items()}
    shape = {g: {k: st.mean(f[k] for f in fs) for k in ['plateau_over_E', 'densification_over_E',
                                                       'E_over_thickness', 'F_times_thickness']}
             for g, fs in groups.items() if fs}
    contrasts = []
    for f in films[6:]:
        if f['true_V2']: continue
        for reference, rs in [('early_V2_six', early), ('late_V2_three', late)]:
            contrasts.append({'ordinal': f['ordinal'], 'name': f['name'], 'reference': reference,
                              'delta_E_bar': f['Elastic Modulus Mean']-st.mean(x['Elastic Modulus Mean'] for x in rs),
                              'delta_F': f['Pore Fraction Mean']-st.mean(x['Pore Fraction Mean'] for x in rs),
                              'interpretation': 'Descriptive alternative-period sensitivity; not a matched causal effect'})
    bath5 = films[14]
    bracket = {'test': bath5['name'], 'reference_names': [films[i]['name'] for i in [13, 15]],
               'delta_E_vs_prior_V2': bath5['Elastic Modulus Mean']-films[13]['Elastic Modulus Mean'],
               'delta_E_vs_following_V2': bath5['Elastic Modulus Mean']-films[15]['Elastic Modulus Mean'],
               'delta_F_vs_prior_V2': bath5['Pore Fraction Mean']-films[13]['Pore Fraction Mean'],
               'delta_F_vs_following_V2': bath5['Pore Fraction Mean']-films[15]['Pore Fraction Mean']}
    water = [r for r in warm if number(r.get('nips_bath_solvent_wt_percent')) == 0]
    nonwater = [r for r in warm if number(r.get('nips_bath_solvent_wt_percent')) == 10]
    history = {'n': len(warm), 'water':len(water), 'bath_10wt':len(nonwater),
               'selected_position_count':sum(int(float(r['screened_position_count'])) for r in warm),
               'strata': {}, 'V2_control_matched_factor_slices': {}}
    for label, subset in [('all_water', water)]+[(c, [r for r in water if r['campaign'] == c])
                                                for c in sorted({r['campaign'] for r in water})]:
        history['strata'][label] = {'n':len(subset), 'correlations':{}}
        for factor in ['polymer_wt','bath_temp','pullcast_speed','coupon_to_bath_wait_time','nips_bath_wait_time','Coupon Humidity Mean']:
            history['strata'][label]['correlations'][factor] = {
                p: pearson(subset, factor, p) for p in ['Elastic Modulus Mean','Pore Fraction Mean']}
    october = [r for r in warm if r['campaign'] == '2026-10-15']
    history['october_all_baths_concentration'] = {
        'n': len(october), 'note': 'Mixed bath contexts; not the water-only October stratum',
        **{p: pearson(october, 'polymer_wt', p)
           for p in ['Elastic Modulus Mean', 'Pore Fraction Mean']}}
    for j, factor in enumerate(FIELDS):
        subset = [r for r in water if all(signature(r)[k] == V2[k] for k in range(8) if k != j)]
        history['V2_control_matched_factor_slices'][factor] = [
            {k:r.get(k) for k in ['name','campaign',factor,'Elastic Modulus Mean','Pore Fraction Mean']} for r in subset]
    november = read(root/'data/results/begins_psf-reproducibility-2026-11-16/psf-water/reproduce.csv')
    nov_v2 = [r for r in november if '_V2_rep' in r['name']]
    result = {'analysis_unit':'one completed synthesis/film; punches and processing variants are not independent films',
              'completed_films':len(films), 'true_V2_completed':sum(f['true_V2'] for f in films),
              'cohorts':summaries, 'shape_diagnostics':shape, 'bath5_temporal_bracket':bracket,
              'historical':history, 'november_V2':stats(nov_v2), 'position_mean_mismatches':mismatches,
              'limitations':['All contrasts retrospective; no causal identification from time-confounded sequence.',
                             'CV sensitivity is numerical, not signed manual acceptance or a repeat quota.',
                             'F, thickness and curve slopes share the compression acquisition/fit.',
                             'Observed RH lacks certified sensor/timing parity and does not verify effective N2 delivery.']}
    (out/'analysis.json').write_text(json.dumps(result, indent=2))
    write_csv(out/'film_summary.csv', films)
    write_csv(out/'reference_sensitivity.csv', contrasts)
    print(json.dumps({k:result[k] for k in ['completed_films','true_V2_completed','cohorts','shape_diagnostics',
                                          'bath5_temporal_bracket','november_V2','position_mean_mismatches']},indent=2))


if __name__ == '__main__':
    main()
