# 科研数据处理与绘图项目工作流规范

## 1. 独立 Nix 环境架构与模块内聚原则
- **路径解耦与子目录锁定**：本项目不依赖外层目录的名称与存放位置，但严格依赖根目录下的独立 Nix 环境子目录（当前为 `./data_processing/` 与 `./matplotlib/`）；**严禁在项目根目录新建 `flake.nix`**，亦不得合并独立环境或擅自统一各自的 `nixpkgs` 频道。
- **环境与模块同源存放**：本项目以独立的 Nix 环境为依赖单元，**所有复用模块必须按依赖归属，存放在对应的 Nix 环境子目录内**（通过各环境 `flake.nix` 的 `shellHook` 自动注入 `PYTHONPATH`）。严禁在项目根目录另建跨环境共享的模块文件夹（如 `utils/`、`src/`、`common/`），严禁跨环境导入模块。
- **根目录执行前提**：由于入口脚本的 Shebang 与 `PYTHONPATH` 均依赖相对路径解析，**所有入口脚本与终端命令必须在项目根目录执行**，不得切换至子目录或上级目录运行。

## 2. 脚本组织与两阶段解耦范式
- **两阶段解耦（常规表征与绘图）**：同时包含计算与出图的任务严格按两阶段解耦，通过标准 `.csv` 中间文件衔接：
  - **阶段一（`*_1.py`，计算与拟合）**：首行 Shebang 固定为 `#!/usr/bin/env -S nix develop ./data_processing --command python3`。通过 `sys.argv` 接收原始实验或结构文件，完成拟合与计算后输出 `.csv`。
  - **阶段二（`*_2.py`，科研出图）**：首行 Shebang 固定为 `#!/usr/bin/env -S nix develop ./matplotlib --command python3`。仅读取阶段一生成的 `.csv` 进行绘图，导出矢量 `.pdf` 并在末尾调用 `matplotlib.pyplot.show()` 预览。
- **单阶段独立脚本**：仅涉及纯计算、结构构建或数据转换的单阶段任务（如 `calculator.py`），直接使用 `./data_processing` 的 Shebang 独立成文，**无需强行拆分为 `_1` 与 `_2`**；同理，直接读取现成 `.csv` 的独立绘图任务可直接使用 `./matplotlib` 的 Shebang。
- **代码区块组织**：入口脚本内部统一按 `# loading`、`# fitting` / `# plotting`、`# annotating`、`# saving` 等语义区块依次编排。
- **无头终端验证**：终端测试绘图脚本时，若需避免 GTK4 窗口阻塞，必须使用 `MPLBACKEND=Agg ./<脚本名>`（或 `MPLBACKEND=Agg nix develop ./matplotlib --command python3 <脚本名>`）验证 `.pdf` 导出，**严禁为了跑通测试而删除脚本末尾的 `matplotlib.pyplot.show()`**。

## 3. 绘图样式与 LaTeX 排版红线
- **样式初始化**：所有绘图入口脚本必须在绘图前 `import style` 并调用 `style.apply_style()`。
- **统一调色板**：所有线条、填充与文字配色**必须**从 `style.ColorPalette` 选取（可用色：`black`、`white`、`gray`、`green`、`green_dark`、`blue`、`blue_dark`、`orange`、`orange_dark`、`purple`、`purple_bright`），严禁硬编码自定义色值或依赖 Matplotlib 默认配色循环。
- **LaTeX 渲染与宏复用**：全局已启用 `text.usetex: True` 并预载 `amsmath`、`bm`、`mhchem`（v4）与 `siunitx`，所有坐标轴标签、图例与标注均须使用原始字符串（`r'...'` / `rf'...'`）：
  - 物理量与单位统一使用 `\unit{...}`、`\qty{...}{...}`，优先复用已定义的单位宏（`\au`、`\atom`、`\hartree`、`\bohr`、`\angstrom`、`\molar`、`\gforce`、`\USD`）。
  - 化学式统一使用 `\ce{...}`，优先复用已定义的体系宏（`\Vthree`、`\Vfour`、`\Vfive`、`\ZnSO`、`\ZnOTf`、`\CCVOH`）。
