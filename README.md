# MarkDown 多模态 RAG 问答助手（整合版）

> 本仓库整合了两个原有项目：
>
> - `MarkDown Agent多模态RAG问答助手/`：基于 LangChain + LangGraph 的 RAG 问答 Agent  
> - `PaddleOCR + Unstrcucted PDF转MarkDown/`：基于 PaddleOCR + Unstructured 的多模态 PDF→Markdown 解析工具  
>
> 以 **MarkDown Agent 多模态 RAG 问答助手** 目录中的 **PDF 文件与向量数据库** 为主，`PaddleOCR` 部分作为辅助的 PDF 解析/预处理模块。

---

## 目录结构说明

- `MarkDown Agent多模态RAG问答助手/`
  - `rag_agent.py`：基于 LangGraph 构建的 RAG 问答 Agent，使用向量库进行检索增强
  - `demo数据/`：示例 PDF、Markdown 文档
  - `mcp_course_materials_db/`：FAISS 向量库（索引文件）
  - 其它：课程相关的 Markdown / PDF 资料

- `PaddleOCR + Unstrcucted PDF转MarkDown/`
  - `多模态PDF.py`：使用 `langchain_unstructured` + `PaddleOCR` 进行 PDF 多模态解析
  - `多模态PDF解析.ipynb`：交互式 Notebook 版本
  - `pdf_images/`：PDF 拆分得到的页面截图/图片
  - `output.md`：解析后的 Markdown 示例

- `requirements.txt`：整合后的统一依赖列表（根目录），两个子项目都可共用

> **注意**：当前并未改动原有两个子项目内部的代码和结构，只是在根目录层面做了“整仓库整合”和说明文档，避免破坏你现有已验证可用的功能。

---

## 环境准备

建议使用 Python 3.10+，并在虚拟环境中安装依赖。

```bash
pip install -r requirements.txt
```

> 如使用 virtualenv / conda / venv，请先创建并激活虚拟环境，再执行安装命令。

---

## 运行 MarkDown 多模态 RAG 问答助手

1. 进入子项目目录：

```bash
cd "MarkDown Agent多模态RAG问答助手"
```

2. 确保已经设置好 `.env` 或环境变量（例如 DeepSeek / OpenAI 相关 key 等）。

3. 运行 RAG Agent：

```bash
python rag_agent.py
```

`rag_agent.py` 会加载 `mcp_course_materials_db/` 中的 FAISS 向量库，并以该库为主进行检索问答，重点围绕 MCP 技术实战课程内容进行多轮对话。

---

## 使用 PaddleOCR + Unstructured 进行 PDF → Markdown 解析

该子模块主要作为“前处理工具”，用于将新的 PDF 文档解析为 Markdown / 文本，后续可以用于构建或更新向量库。

1. 进入目录：

```bash
cd "PaddleOCR + Unstrcucted PDF转MarkDown"
```

2. 将待解析的 PDF 放在此目录下，并在 `多模态PDF.py` 中设置对应的 `file_path`。

3. 运行脚本：

```bash
python 多模态PDF.py
```

脚本会使用 Unstructured + PaddleOCR 对 PDF 进行高分辨率解析，自动识别中英文文本、表格等结构，结果可参考 `output.md` 或你在脚本中指定的输出方式。

> 后续你可以根据解析得到的 Markdown / 文本，再编写单独的“构建向量库”脚本，将这些内容加入到 `MarkDown Agent多模态RAG问答助手/mcp_course_materials_db/` 中，以扩展 RAG 问答的知识范围。

---

## Git 仓库初始化与推送建议

在当前根目录（即本 README 所在目录）下初始化 Git 仓库，并以此作为统一的项目仓库：

```bash
git init
git add .
git commit -m "初始化 MarkDown 多模态 RAG 问答助手（整合 PaddleOCR + RAG Agent）"
```

然后在 GitHub / Gitee 等平台上创建远程仓库，并关联推送，例如：

```bash
git remote add origin <你的远程仓库地址>
git push -u origin main
```

---

## 后续可拓展方向（建议）

- **向量库更新脚本**  
  新增一个独立脚本（如 `build_vector_store.py`），从 PaddleOCR 解析得到的 Markdown/文本中构建或更新 `mcp_course_materials_db`。

- **统一入口脚本**  
  在根目录增加 `main.py`，提供统一命令行界面：
  - 解析 PDF → 生成 Markdown  
  - 根据新内容更新向量库  
  - 启动 RAG 问答服务  

- **前端 UI / API 封装**  
  使用 FastAPI / Streamlit / Gradio 等封装一个 Web 界面，使多模态 RAG 问答助手更易于使用与演示。


