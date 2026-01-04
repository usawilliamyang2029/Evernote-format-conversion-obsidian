# Evernote to ENEX Exporter (Python)
A simple, interactive Python script to export Evernote notes (both China/Yinxiang and international versions) to ENEX format using the `evernote-backup` CLI tool. Designed for seamless migration to Obsidian or other note-taking apps that support ENEX imports.

## Overview
This script automates the full workflow of initializing, syncing, and exporting Evernote data to ENEX files—eliminating the need to manually run multiple `evernote-backup` commands. It includes interactive prompts, error handling, and cross-platform compatibility (Windows/macOS/Linux).

## Features
- ✅ Interactive input for Evernote Developer Token
- ✅ Toggle between Evernote China (Yinxiang) and international version
- ✅ Customizable export directory (with sensible default path)
- ✅ Automatic error checking for command execution
- ✅ Clear progress feedback and user-friendly prompts
- ✅ Graceful handling of keyboard interrupts (Ctrl+C)

## Prerequisites
### 1. Python Environment
- Python 3.8 or higher (check with `python --version` or `python3 --version`)

### 2. Evernote Developer Token
- **Evernote China (Yinxiang)**: Get token from [https://app.yinxiang.com/api/DeveloperToken.action](https://app.yinxiang.com/api/DeveloperToken.action)
- **International Evernote**: Get token from [https://www.evernote.com/api/DeveloperToken.action](https://www.evernote.com/api/DeveloperToken.action)
  > Note: Tokens are shown only once—save it securely after generation.

### 3. Install `evernote-backup`
Install the core CLI tool via pip:
```bash
pip install evernote-backup
# Or use pip3 if Python 2 is default:
pip3 install evernote-backup
```

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/evernote-enex-exporter.git
   cd evernote-enex-exporter
   ```
2. Save the script as `evernote_export.py` (or use the existing filename)

## Usage
### Run the Script
```bash
python evernote_export.py
# Or python3 for macOS/Linux:
python3 evernote_export.py
```

### Step-by-Step Workflow
1. When prompted, paste your Evernote Developer Token (no spaces)
2. Select whether to use Evernote China (default: `y` for yes)
3. Enter a custom export directory (or press Enter to use the default: `~/Evernote_Enex_Export`)
4. The script will:
   - Initialize the local database for evernote-backup
   - Sync all your Evernote notes (first sync may take time for large datasets)
   - Export each notebook as a separate ENEX file to your target directory

### Example Output
```
=== 印象笔记导出为 .enex 工具（基于 evernote-backup）===

请输入你的开发者 Token: your-token-here
是否使用印象笔记中国版（Yinxiang）？(y/n，默认 y): y
请输入导出目录（回车使用默认: /Users/your-name/Evernote_Enex_Export）: 

开始初始化数据库...
开始同步所有笔记（首次可能需要较长时间，请耐心等待）...
开始导出 .enex 文件到: /Users/your-name/Evernote_Enex_Export

导出完成！
文件保存在: /Users/your-name/Evernote_Enex_Export
每个笔记本会生成一个独立的 .enex 文件，可直接用 Obsidian Importer 导入。
```

## Post-Export Usage
1. Open Obsidian
2. Install the "Importer" community plugin
3. Select "Evernote (.enex)" as the import format
4. Import the ENEX files from your export directory

## Troubleshooting
### Common Issues
1. **Command execution failed**:
   - Verify `evernote-backup` is installed (run `evernote-backup --version` to check)
   - Ensure your Developer Token is valid (re-generate if expired)
   - For China version: Confirm `--backend china` flag is applied (script handles this automatically)

2. **Sync stuck or slow**:
   - Check network connectivity
   - Reduce sync load by limiting notebook scope (modify script to add `--notebook "Notebook Name"` to sync command if needed)
   - Avoid interrupting the sync process for large datasets

3. **Permission errors for export directory**:
   - Choose a directory with write permissions (e.g., user home folder)
   - Manually create the export directory before running the script

## Customization
Modify the following variables in the script to fit your needs:
- `default_dir`: Change the default export path (line 24)
- Add `--notebook "Notebook Name"` to `init_cmd`/`sync_cmd` to export only specific notebooks
- Adjust error handling logic in `run_command()` for custom error messages

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments
- Built on top of [evernote-backup](https://pypi.org/project/evernote-backup/) (the core tool for Evernote data sync/export)
- Designed for seamless migration to [Obsidian](https://obsidian.md/)

## Disclaimer
This script is for personal use only. Ensure compliance with Evernote's API Terms of Service before use. The author is not responsible for data loss or API violations. Always back up your Evernote data before running exports.
