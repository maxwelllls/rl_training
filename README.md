# S10 v179：公开仿真与复测证据

配套 [训练 PR46](https://github.com/DeepRoboticsLab/rl_training/pull/46) 与 [SDK PR17](https://github.com/DeepRoboticsLab/sdk_deploy/pull/17)，申请官方实机验证。

`S10_Task1_v179_simulation_submission.zip` 包含 ONNX/TorchScript、完整推理再导出源码及专用参数、589 运行器、12200 合成帧、498 项低速候选测试指标、300 官方地形条件对照、代表性轨迹，以及同行冻结版本复测报告。同行原始轨迹归档不公开；只保留冻结源码链接、测试方法、汇总指标和我方复测脚本，不包含第三方完整源码。未发布训练观测集、BC 池、估计器训练标签或优化器。

```bash
python download_and_verify.py --output /tmp/s10_v179
cd /tmp/s10_v179/S10_Task1_v179
python verify_cpu_replay.py
```

只下载到指定目录，校验归档及所有包内文件的 SHA256。依赖 Python3.11、numpy、onnxruntime。再导出另需 Torch/ONNX，MuJoCo 复跑另需官方本地 MJCF；具体版本与命令在包内。

同行问题限于报告内的冻结提交和条件。修复位于我方实现；没有修改他人仓库。高 Y 饱和、负载相关误差和部分单关节转矩 RMS 上升仍存在，不能视为真实温升结论。尚未完成实机步态观感、16 关节温升、ARM 集成及官方越障验收。
