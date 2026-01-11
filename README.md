# 🚀 LibreFlow: High-Speed Document Harvest (by JayQ)

**LibreFlow** is a performance-oriented, multi-threaded document conversion engine built with **Python**. It is specifically engineered to transform massive volumes of documents (Docx, Doc, RTF) into PDFs with industrial-grade stability and speed.↳

> **Performance Benchmark**: Successfully converted **100+ complex documents in 17 seconds** on a standard i7 processor.

## 🛠️ Technical Highlights

- **Parallel Processing Core**: Leverages Python's `multiprocessing` to saturate multi-core CPUs, breaking the "single-instance" limitation of traditional office suites.↳
- **Isolated Environment (Stealth Mode)**: Each conversion task runs in a unique, MD5-hashed User Profile. This prevents process collision and ensures 100% thread safety.↳
- **Format Heritage**: Powered by the robust **LibreOffice** engine—a tribute to the open-source legacy of StarOffice and Sun Microsystems. It handles legacy `.doc` and `.rtf` with precision that pure Python libraries cannot match.↳
- **Intelligent Path Mapping**: Offers two modes: `Mirror` (preserves directory trees) and `Collect` (aggregates outputs), designed for massive data migration.↳

## 📖 Quick Start

1. **Environment Setup**:↳

   - Install **LibreOffice** (v7.0+ recommended).
   - Ensure **Python 3.8+** is installed.

2. **Configuration**:↳

   - Rename `config.json.example` to `config.json`.↳
   - Update `libre_path` to point to your `soffice.exe` and set your `input_dir`.↳

3. **Execution**: **Bash**↳

   Bash

   ```
   python main.py
   ```

## ⚙️ Configuration Details (`config.json`)

To get started, configure the following fields in your `config.json`:↳

| **Field**         | **Description**                                              | **Example Value**      |
| ----------------- | ------------------------------------------------------------ | ---------------------- |
| `libre_path`      | **Path to LibreOffice executable**. On Windows, it's usually `soffice.exe`. | `"C:/.../soffice.exe"` |
| `input_dir`       | **Source directory** containing the files you want to convert. | `"data/input"`         |
| `output_dir`      | **Target directory** where the converted PDFs will be stored. | `"data/output"`        |
| `max_workers`     | **Parallelism**. Number of concurrent processes. Recommended: `CPU Cores - 1`. | `8`                    |
| `timeout`         | **Safety limit (seconds)**. Time allowed per file before the process is killed. | `120`                  |
| `conversion_mode` | **Output structure**. `0` for Mirror (folders), `1` for Collect (flat list). | `1`                    |
| `from_ext`        | **Source formats**. List of extensions to scan for.          | `[".docx", ".doc"]`    |
| `to_ext`          | **Target format**. The extension of the generated file.      | `"pdf"`                |

## 🏛️ Acknowledgements & Open Source Spirit

This project stands on the shoulders of giants. **LibreFlow** is a tribute to the **LibreOffice/OpenOffice** community. By wrapping their decades of document-parsing expertise in a modern, asynchronous Python framework, we bridge the gap between "heavyweight desktop software" and "high-speed automated pipelines."↳

------

**💡 If you have custom automation or data extraction needs, feel free to contact me: [JayQ.io@proton.me](mailto:JayQ.io@proton.me)**