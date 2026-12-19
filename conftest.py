"""Skips for the public archive.

The private working repository also holds experiment records (docs/), generated Kaggle
notebooks (kernels/) and a few third-party files that are not republished (see README.md and
NOTICE). The tests below read those files, so they cannot run here. They are skipped with a
reason instead of being deleted, so the list shows exactly what is not exercised.
"""
import pytest

_REASON = "needs files that are not part of the public archive (see README.md)"

# Modules that fail at import time without the omitted files.
collect_ignore = [
    "tests/test_ranker_query_fold_cv.py",
]

_SKIP = {
    "tests/test_a15_process_metrics.py::test_real_inputs_parse",
    "tests/test_adduct_ll_queryfold.py::test_visible_vocab_matches_saved_counts",
    "tests/test_align_speed_kernel.py::test_committed_kernel_matches_generator",
    "tests/test_e2e_timing_kernel.py::test_committed_kernel_matches_generator",
    "tests/test_e2e_timing_v3.py::test_committed_kernel_matches_generator",
    "tests/test_e2e_timing_v3.py::test_compile_gate_fires",
    "tests/test_e2e_timing_v3.py::test_gl_jobs_file_is_fixed_head_4000",
    "tests/test_e2e_timing_v3.py::test_notebook_size_compile_roundtrip",
    "tests/test_e2e_timing_v3.py::test_size_gate_fires",
    "tests/test_e2e_timing_v4.py::test_committed_kernel_matches_generator",
    "tests/test_e2e_timing_v4.py::test_compile_gate_fires",
    "tests/test_e2e_timing_v4.py::test_notebook_size_compile_roundtrip",
    "tests/test_e2e_timing_v4.py::test_size_gate_fires",
    "tests/test_fpnet_full_kernel.py::test_committed_kernel_matches_generator[1]",
    "tests/test_fpnet_full_kernel.py::test_committed_kernel_matches_generator[2]",
    "tests/test_fpnet_v2_power.py::test_required_sets_file_matches_script",
    "tests/test_judge_holdout.py::test_constants_fixed",
    "tests/test_lambdarank_harness.py::test_committed_experiments_csv_header",
    "tests/test_ledger_rows.py::test_dirty_mark_and_lf",
    "tests/test_metric_key.py::test_expected_values_of_key_cases",
    "tests/test_metric_key.py::test_local_equals_official[dup_before_hit]",
    "tests/test_metric_key.py::test_local_equals_official[dup_stereo_isomers]",
    "tests/test_metric_key.py::test_local_equals_official[multi_truth_none]",
    "tests/test_metric_key.py::test_local_equals_official[multi_truth_second]",
    "tests/test_metric_key.py::test_local_equals_official[protonated_amine]",
    "tests/test_metric_key.py::test_local_equals_official[salt_hcl]",
    "tests/test_metric_key.py::test_local_equals_official[salt_sodium]",
    "tests/test_metric_key.py::test_local_equals_official[stereo_ez]",
    "tests/test_metric_key.py::test_local_equals_official[stereo_flip]",
    "tests/test_metric_key.py::test_local_equals_official[stereo_only]",
    "tests/test_metric_key.py::test_local_equals_official[stereo_pins_tautomer]",
    "tests/test_metric_key.py::test_local_equals_official[stereo_pins_tautomer_rev]",
    "tests/test_metric_key.py::test_local_equals_official[tautomer_keto_enol]",
    "tests/test_metric_key.py::test_local_equals_official[tautomer_pyridone]",
    "tests/test_metric_key.py::test_local_equals_official[unparseable_candidate]",
    "tests/test_metric_key.py::test_local_equals_official[zwitterion]",
    "tests/test_metric_key.py::test_to_key_matches_official_canonicalizer",
    "tests/test_sanpier_fold0.py::test_kernel_files_match_generator_and_compile",
    "tests/test_select_fp_bits.py::test_b_matches_engine2_fp_and_mass",
    "tests/test_sim1_trial.py::test_default_build_keeps_committed_cells_except_constants",
    "tests/test_version_a_bag5.py::test_bag5_notebook_size_compile_and_contents[bag5]",
    "tests/test_version_a_bag5.py::test_bag5_notebook_size_compile_and_contents[bag5_timing]",
    "tests/test_version_a_bag5.py::test_bag5_size_gate_fires",
    "tests/test_version_a_bag5.py::test_committed_bag5_kernels_match_generator[bag5]",
    "tests/test_version_a_bag5.py::test_committed_bag5_kernels_match_generator[bag5_timing]",
    "tests/test_version_a_bag5.py::test_default_fold0_notebook_is_byte_identical_to_308",
    "tests/test_version_a_bag5.py::test_main_default_writes_identical_kernel",
    "tests/test_version_a_kernel.py::test_devmatch_record_is_current",
    "tests/test_version_a_kernel.py::test_version_a_training_kind_is_exp016",
}


def pytest_collection_modifyitems(config, items):
    for item in items:
        if item.nodeid in _SKIP:
            item.add_marker(pytest.mark.skip(reason=_REASON))
