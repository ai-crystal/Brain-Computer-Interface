# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 膜电位 | membrane potential | 神经元膜内外的电压差，静息时约 -70 毫伏 |
| 动作电位 | action potential | 膜电位的一次快速去极化与复极化，是神经元传递信息的基本事件 |
| 突触后电位 | postsynaptic potential, PSP | 突触输入在神经元胞体或树突上引起的局部电压起伏 |
| 局部场电位 | local field potential, LFP | 电极附近一群神经元突触活动的低频总和电压 |
| 脑电图 | electroencephalogram, EEG | 头皮电极记录到的皮层电活动总和 |
| 皮层脑电图 | electrocorticography, ECoG | 直接放在皮层表面的电极记录到的信号 |
| 锋电位 | spike | 细胞外电极记录到的单个神经元动作电位波形 |
| 多单元活动 | multi-unit activity, MUA | 电极附近多个神经元放电叠加成的信号 |
| 带通滤波 | band-pass filtering | 只保留某段频率、滤掉其余成分的处理 |
| 陷波滤波 | notch filtering | 只滤掉很窄一段频率的处理，常用来去工频 |
| 工频干扰 | power-line interference | 电网在记录里引入的 50 或 60 赫兹及其谐波 |
| 参考电极 | reference electrode | 为放大器提供公共基准电压的电极 |
| 独立成分分析 | independent component analysis, ICA | 把混合信号拆成相互独立的成分的盲源分离方法 |
| 伪影子空间重建 | Artifact Subspace Reconstruction, ASR | 在线去除脑电中大幅伪迹的自动方法 |
| 眼电 | electrooculogram, EOG | 眼球运动和眨眼产生的电信号伪迹 |
| 肌电 | electromyogram, EMG | 肌肉收缩产生的电信号，常混进脑电里 |
| 锋电位分类 | spike sorting | 把电极上叠加的波形分到各个神经元的处理 |
| 阈值检测 | threshold detection | 用电压阈值找出锋电位事件的第一步 |
| 模板匹配 | template matching | 把波形与若干模板比对来归属类别 |
| 不应期 | refractory period | 神经元放电后短时间内不能再放电的时段 |
| 隔离度 | isolation quality | 一个单元与其他单元及噪声分得开程度 |
| 假阳性 | false positive | 把噪声或别的单元的波形误判成某个单元 |
| 带功率 | band power | 某个频段内信号功率的度量，是最常用的脑电特征 |
| 共空间模式 | common spatial patterns, CSP | 用空间滤波放大两类任务差异的特征方法 |
| 黎曼几何 | Riemannian geometry | 把协方差矩阵当作黎曼流形上的点做分类 |
| 线性判别分析 | linear discriminant analysis, LDA | 找一条直线把两类尽量分开的分类器 |
| 支持向量机 | support vector machine, SVM | 找间隔最大的决策边界的分类器 |
| 逻辑回归 | logistic regression | 输出类别概率的线性分类器 |
| 岭回归 | ridge regression | 带二范数惩罚的线性回归，防止过拟合 |
| 维纳滤波 | Wiener filter | 把输入线性映射到输出的最小均方误差滤波 |
| 卡尔曼滤波 | Kalman filter | 用预测与更新两步估计隐状态的递推算法 |
| 隐马尔可夫模型 | hidden Markov model, HMM | 用隐状态序列解释观测序列的生成式模型 |
| 生成式模型 | generative model | 先对数据分布建模、再求类别的模型 |
| 判别式模型 | discriminative model | 直接对类别边界建模的模型 |
| 循环神经网络 | recurrent neural network, RNN | 带循环连接、能处理序列的神经网络 |
| LFADS | latent factor analysis via dynamical systems | 从锋电位推断隐动态的变分自编码器 |
| 词错误率 | word error rate, WER | 语音或打字解码中错词占应说词的比例 |
| 语言模型 | language model | 估计词序列概率的模型，用来给解码结果重打分 |
| 域适应 | domain adaptation | 让模型在目标域数据少时仍有效的迁移方法 |
| 数据泄漏 | data leakage | 训练时看到了测试信息，导致指标虚高 |
| 类别不平衡 | class imbalance | 各类样本数量悬殊，会扭曲准确率等指标 |
| BCI 文盲 | BCI illiteracy | 一部分用户无论怎么训练都难以控制 BCI 的现象 |
| 闭环 | closed loop | 系统输出实时反馈给用户、用户据此调整的循环 |
| 延迟 | latency | 从用户意图到系统输出反馈之间的时间差 |
