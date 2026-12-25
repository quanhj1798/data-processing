# 科研数据处理与绘图项目工作流规范

本规范基于全局工作流与编码边界规范（全语义无缩写命名、PEP 8 79 字符行宽与大小写命名约定、Nix 声明式依赖与非沙箱终端执行），针对本项目已定型的双环境隔离架构、表征数据处理及出版级科研绘图范式作项目级锁定。

## 1. 双 Nix 环境隔离架构与目录边界
- **子环境职责与依赖隔离**：项目根目录**严禁新建 `flake.nix`**，亦不得合并独立环境或擅自更改、统一各环境的 `nixpkgs` 频道与 `flake.lock`：
  - **`./data_processing/`（数据处理、结构解析与谱学拟合环境）**：封装 `numpy`、`pandas`、`openpyxl`、`lmfit`、`lmfitxps`（本地源码构建）、`pymatgen-core`（本地源码构建）、`pymatgen`（本地源码构建）及标准库高精度计算模块，专职原始实验/晶体结构文件解析、物理量换算、特征提取、理论衍射模拟与非线性分峰拟合。
  - **`./plotting/`（科研绘图与 LaTeX 排版环境）**：封装 `pandas`、`matplotlib` 与 `texliveFull`（LaTeX 渲染引擎），专职读取整洁 `.csv` 中间数据并静默生成出版级 `.pdf` 矢量图。
- **环境与模块同源内聚**：所有复用模块必须按依赖归属存放在对应的 Nix 环境子目录内（各环境 `flake.nix` 已通过 `shellHook` 将自身目录注入 `PYTHONPATH`，如 `./plotting/style.py`）。**严禁**在项目根目录新建 `utils/`、`src/`、`common/` 等跨环境共享目录，**严禁**跨环境导入模块。
- **根目录执行前提**：所有顶层入口脚本统一存放在项目根目录；由于 Shebang 与 `PYTHONPATH` 均依赖相对于项目根目录的路径解析，**所有脚本运行与终端命令必须在项目根目录执行**，不得切换工作目录。
- **核心文件变更确认**：修改 `./data_processing/flake.*`、`./plotting/flake.*` 或跨脚本公共样式模块 `./plotting/style.py`，以及删除任何现有文件前，必须先说明改动原因并等待确认。

## 2. 脚本分类、命名与两阶段解耦范式
- **全语义脚本文件名**：顶层脚本文件名必须使用**完整的英文全语义 `snake_case` 名称**，严禁使用实验表征或方法的领域缩写（例如：必须命名为 `x_ray_diffraction_*.py`、`x_ray_photoelectron_spectroscopy_*.py`、`cyclic_voltammetry_*.py`、`galvanostatic_intermittent_titration_technique_*.py`，严禁 `xrd_*.py`、`xps_*.py`、`cv_*.py`、`gitt_*.py`）。
- **入口脚本与复用模块分离**：
  - **入口脚本**（位于项目根目录、直接运行以执行计算或绘图的顶层脚本）：首行必须添加 `#!/usr/bin/env -S nix develop <对应flake路径> --command python3`（路径为 `./data_processing` 或 `./plotting`），并赋予可执行权限（`chmod +x`）。
  - **复用模块**（位于环境子目录内、封装类/函数/常量/样式仅供 `import` 的文件，如 `plotting/style.py`）：**严禁**添加 Shebang 与可执行权限（保持 `0644`）；保持纯粹的声明式定义，被 `import` 时不得触发文件读写、图像导出或耗时计算等顶层副作用。
- **两阶段解耦（常规表征与绘图）**：同时包含数据处理/拟合与科研出图的任务，严格拆分为两个独立阶段，仅通过标准 `.csv` 中间文件（`index=False`）衔接：
  - **阶段一（`<表征全称>_1.py`，计算与拟合）**：Shebang 固定指向 `./data_processing`。通过 `sys.argv[1:]` 接收外部或本地原始实验文件（`.csv`、`.txt`、`.xlsx` 等，按仪器输出格式显式指定 `skiprows`、分隔符及 `gbk` 等编码）或结构文件（`.cif`），完成单位换算、切片提取或分峰拟合后导出全语义列名 `.csv`，**绝不混入绘图逻辑**。
  - **阶段二（`<表征全称>_2.py`，科研出图）**：Shebang 固定指向 `./plotting`。**仅**通过 `pandas.read_csv()` 读取阶段一输出的 `.csv` 进行绘图与标注（不直接读取原始仪器文件，亦不做复杂数值拟合），直接静默导出矢量 `.pdf`（单图默认 `figure.pdf`，多独立图命名为 `figure_<语义后缀>.pdf`），不调用 `matplotlib.pyplot.show()` 等交互式弹窗预览。
- **单阶段独立脚本**：仅涉及纯数值计算、常数换算或数据转换的任务（如高精度 `decimal` 计算脚本 `calculator.py`），直接使用 `./data_processing` 的 Shebang 独立成文，**无需强行拆分为 `_1` 与 `_2`**；同理，直接读取现成标准 `.csv` 的纯绘图任务可直接使用 `./plotting` 的 Shebang 独立成文。

## 3. 脚本内部结构与编码特化约定
- **导入分段与初始化空行**：严格按“标准库（如 `sys`、`decimal`）→ 第三方库（`lmfit`、`matplotlib.pyplot`、`numpy`、`pandas`、`pymatgen.*`）→ 本地环境模块（`style`）”分段排列，段间空 1 行；导入块结束后空 **2 行**（绘图脚本在此处紧接调用 `style.apply_style()`，再空 1 行进入首个业务区块；若含局部辅助函数，按 PEP 8 置于导入块后并以双空行分隔）。
- **扁平化中文语义区块**：入口脚本主体采用线性扁平结构（无需冗余的 `if __name__ == '__main__':` 包装），统一使用顶层中文注释按序划分逻辑区块：
  - **阶段一区块**：`# 加载数据`（或 `# 加载与处理数据`）→ `# 拟合<具体对象>`（有拟合步骤时按谱峰分段）→ `# 保存数据`（纯换算计算脚本使用 `# 换算常量` → `# 计算`）。
  - **阶段二区块**：`# 加载数据` → `# 绘图`（多独立图写为 `# 绘制<具体对象>`）→ `# 标注`（多独立图写为 `# 标注<具体对象>`，无标注可省）→ `# 保存图像`。
- **全语义标识符特化（杜绝科学计算惯用简写）**：
  - 严禁使用 `fig`、`ax`、`df`、`arr`、`idx` 等简写；数据结构变量须体现类型或业务语义（如 `data_frame_experimental`、`array_experimental`），物理常数等模块级常量严格采用 `UPPER_SNAKE_CASE`（如 `CONVERSION_FACTOR_ATOMIC_UNIT_TO_ELECTRON_VOLT`），多组平行曲线合并导出的 `.csv` 列名统一采用 `<物理量>_<序号>`（从 `1` 起始，如 `voltage_1`、`intensity_2`）。
  - 画布与坐标轴必须解包为 `figure, <具体业务坐标轴名> = matplotlib.pyplot.subplots()`（如 `figure, voltammetry_curves`、`figure, diffraction_peaks`；双轴如 `coulombic_efficiency = cycling_performance.twinx()`；主图与残差联图如 `figure_carbon_1s, (fitting_carbon_1s, residual_carbon_1s)`）。
- **静态出图与终端验证**：所有绘图脚本均采用非交互式静态导出模式，在项目根目录直接运行 `./<脚本名>`（或 `nix develop ./plotting --command python3 <脚本名>`）即可静默导出 `.pdf` 并退出，**严禁在脚本中添加 `matplotlib.pyplot.show()`、`ion()` 或 `pause()` 等交互弹窗阻塞调用**。

## 4. 绘图视觉规范与 LaTeX 排版红线
- **全局样式基准**：所有绘图入口脚本必须在绘图前 `import style` 并调用 `style.apply_style()`（预设 `4 × 3` 英寸画布、`figure.autolayout: True`、`600 dpi`、灰色 `1 pt` 轴框与刻度、黑色 `10 pt` 刻度值、`12 pt` Helvetica 与 `newtxsf` 无衬线数学字体）；除非特定子图局部字号微调，不得擅自覆盖全局字体配置或开启网格线。
- **统一调色板与视觉惯例**：所有线条、散点、填充区域与彩色标注文字**必须**显式从 `style.ColorPalette` 选取（可用属性：`black`、`white`、`gray`、`green`、`green_dark`、`blue`、`blue_dark`、`orange`、`orange_dark`、`purple`、`purple_bright`），严禁硬编码色值或依赖 Matplotlib 默认配色循环：
  - **多曲线与散点**：多组平行实验对比曲线优先依次使用 `blue`、`orange`、`purple`（常规实线 `linestyle='solid', linewidth=1.5`）；循环性能或原始实验散点优先采用空心圆（`marker='o'`，配合 `facecolors='none'` 或 `markerfacecolor='none'`）。
  - **谱学拟合与参考线**：标准衍射卡片（`vlines`）、拟合总曲线与本底（`linewidth=1.5`）、常规组分峰（`linewidth=1.2`）及残差曲线（`linewidth=0.9`）统一采用 `black`，核心价态特征峰可使用 `fill_between(..., alpha=0.3, edgecolor='none')` 搭配 `blue`、`orange` 等主题色高亮填充；零线与辅助基准线（`axhline` / `axvline`）统一采用灰色虚线（`linestyle='dashed', linewidth=1.2, color=style.ColorPalette.gray`）。
- **坐标轴脊、联图与图例细节**：
  - **任意强度谱图**（如 XRD、Raman、EPR 等纵轴无绝对标度的谱图）：统一隐藏上、左、右三条轴脊（`spines[['top', 'left', 'right']].set_visible(False)`）并关闭左轴刻度与标签（`tick_params(left=False, labelleft=False)`）。
  - **拟合残差联图**（如 XPS）：采用 `nrows=2, gridspec_kw={'height_ratios': [5, 1], 'hspace': 0}, sharex=True` 紧贴排布，主图隐藏底轴与左轴刻度，残差子图隐藏左轴刻度并以灰色虚线标出 `y=0`。
  - **图例与标注定位**：图例统一去除外框（`legend(frameon=False)`）；测试条件等全局文本标注优先使用轴相对坐标（`transform=<axes>.transAxes`），谱峰归属标注优先使用 X 轴数据与 Y 轴相对混合坐标（`transform=<axes>.get_xaxis_transform(), horizontalalignment='center'`）。
- **LaTeX 语法与宏白名单（严格对齐 `plotting/style.py`）**：
  - 全局已启用 `text.usetex: True` 并预载 `amsmath`、`newtxsf`、`bm`、`mhchem`（v4）与 `siunitx`，所有坐标轴标签、图例与标注文本必须使用原始字符串（`r'...'` 或 `rf'...'`）。
  - **轴标签句式**：统一采用 `Physical quantity (\unit{...})`（仅句首字母大写，括号前空一格；无量纲或计数轴如 `Cycle number`、`Residual` 直接书写名称）。
  - **物理量、单位与化学式**：数值带单位统一使用 `\qty{...}{...}`（需保留显式正号时写为 `\qty[retain-explicit-plus=true]{+1}{...}`），纯单位使用 `\unit{...}`，化学式、化学键与价态统一使用 `\ce{...}`（如 `\ce{V2O5.nH2O}`、`\ce{O-C=O}`、`\ce{V^{IV}}`）。
  - **预定义扩展宏边界**：除 `siunitx` 标准内置单位宏外，`plotting/style.py` 当前**仅**额外声明了 `\angstrom`（Å）、`\hartree`（$E_{\mathrm{h}}$）、`\bohr`（$a_0$）、`\gforce`（$g$）四个单位宏，**未定义** `\au`、`\molar` 等非标单位宏或任何特定课题体系宏（如 `\Vfour` 等）。严禁在脚本中直接调用未在 `style.py` 声明的自定义宏（任意单位请直接书写 `(a.u.)`，价态与电解液体系请直接使用标准 `\ce{...}` 与 `\qty{...}{...}` 组合表达）。
