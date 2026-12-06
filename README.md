# S10 task1 factory fine-tuning v110 evidence

Immutable simulation evidence, source snapshots, training checkpoints/data, exact model, per-case traces and report. No physical robot was operated and official acceptance has not occurred.

Archive: S10_Task1_FactoryFinetune_v110.zip, 273331013 bytes, SHA256 `2969fe8f4096b726c83a37f74a865ad98d19adb7d53776da29af73ff9b452c28`.
Model SHA256: `cd0572137bf303f977f9547190b217873726860aa72acf87a08018226dad4497`.

Run `python download_and_verify.py` to download/join/check all six Git-sized parts (Python standard library only). An existing checkout can be joined with `--local-parts . --directory joined`.

[Code and portable reproduction](https://github.com/maxwelllls/rl_training/tree/s10-low-speed-bounty-01-v59/experiments/s10_low_speed/factory_finetune). [Main PR](https://github.com/DeepRoboticsLab/rl_training/pull/46).

The 300 matched terrain cases preserve all73 original crossings and add74, with no new failure. Some individual motor RMS values and transition P99 target steps remain higher; torque proxies do not establish motor temperature. See the full report for numerical limits and pending real-robot checks.
