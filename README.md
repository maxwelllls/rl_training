# S10 task1 v120: simulation results for official hardware validation

This branch publishes only the current model, source/configuration, and synthetic simulator output results requested for review. Full training observation datasets, BC pools and estimator-training label collections are excluded. The branch has no history containing the rejected full-data staging commit.

[Training PR46](https://github.com/DeepRoboticsLab/rl_training/pull/46) · [SDK PR17](https://github.com/DeepRoboticsLab/sdk_deploy/pull/17) · [Application thread](https://developer.deeprobotics.cn/community/t/1-s10-v59/348)

```bash
python download_and_verify.py --directory verified
# Or join an existing checkout without network:
python download_and_verify.py --local-parts . --directory verified
```

Archive: S10_Task1_v120_simulation_submission.zip, 273433784 bytes, SHA256 `e2832178ddbed06203a0ba9bc65a5ad615b1fb3c4271ef6797c16f94eef177dc`.
ONNX SHA256: `0c5f2eb25c6e7e6e8480d72fc963753df125641ad02fc9da91bf0725ddd4b0bd`. See curated_inventory.json for every included file.

Includes606 independent factory/v110/candidate simulation runs,21 dynamic runs,10 rendered clips,300 candidate terrain conditions and factory references, exact model/checkpoint, reviewable source/configuration, SDK checks and minimal CPU replay. No physical robot was operated. Gait smoothness/appearance and actual temperatures of all16 joints remain pending official tests, together with real positive response, obstacles and ARM. Torque proxies are not temperatures and official acceptance has not occurred.
