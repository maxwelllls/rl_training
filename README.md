# S10 任务1 v59：完整离线证据包

本分支使用普通 Git 分片保存约397 MiB的不可变交付包，每片45 MiB以内。分片不进入训练代码 PR；无需 Git LFS、外部网盘或额外凭据。

关联悬赏：https://developer.deeprobotics.cn/community/t/1-20-000-s10/336

- [训练/导出/验证源码与策略权重](https://github.com/maxwelllls/rl_training/tree/s10-low-speed-bounty-01-v59/experiments/s10_low_speed)
- [SDK PR #17](https://github.com/DeepRoboticsLab/sdk_deploy/pull/17)
- [分片大小和哈希清单](manifest.json)
- [下载、合并与校验脚本](download_and_verify.py)

## 下载

下载本分支的 `download_and_verify.py`，运行：

```bash
python download_and_verify.py --directory ./s10_evidence
```

或者仅克隆证据分支，在本地合并：

```bash
git clone --single-branch --branch evidence/s10-low-speed-v59 https://github.com/maxwelllls/rl_training.git s10_evidence_parts
python s10_evidence_parts/download_and_verify.py --local-parts s10_evidence_parts --directory ./s10_evidence
```

脚本逐片校验、校验完整归档 SHA256，并检查全部 ZIP CRC。解压归档后，从 `README.txt` 和 `report.html` 开始。包内含模型、SDK补丁、完整源码、视频、MuJoCo轨迹、紧凑GPU轨迹、物理子步积分、候选选择与失败记录、704个文件校验和完整复现步骤。原始GPU逐帧关节力矩/速度的大文件仍在训练机，源路径和哈希记录在包内 `data_packaging.json`。

完整归档 SHA256：`15be766019a634091f981fddc6f035c3ab9241297c92fb97788ba9dafa53d71d`

最终 ONNX SHA256：`dfa52f3ee526ec4905ecb6684fbc59962d74ff020763aab55e374ac05b2df7b3`

## 已完成的离线验证

81项工程检查通过。333个60秒MuJoCo场景全部响应、无跌倒；四组600秒MuJoCo、1ms复核、直接切换、原生SDK与CPU/CUDA数值一致性检查通过。Isaac侧移和转向各200个体负载/噪声/推扰60秒全部响应、无终止。Isaac侧移40个体、附加3kg、随机物理与重复推扰600秒：全部响应、无终止，侧移均速0.036607m/s，物理子步力矩平方积分为原版49.21%，最大关节RMS为62.85%。

响应筛选是对应方向均值>0.01且无跌倒/终止，这是工程阈值，不是官方误差容差。仍存在瞬时速度波动、跨轴漂移和部分单关节RMS上升。力矩代理不等于温度。ARM部署、真机逐电机温升、步态美观及同条件越障仍需官方实测；本材料不声称官方全部验收通过。
