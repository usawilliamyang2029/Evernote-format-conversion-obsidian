import subprocess
import sys
import os


def run_command(command):
    """运行命令并检查错误"""
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"命令执行失败: {' '.join(command)}")
        sys.exit(1)


def main():
    print("=== 印象笔记导出为 .enex 工具（基于 evernote-backup）===\n")

    # 输入 Token
    token = input("请输入你的开发者 Token: ").strip()
    if not token:
        print("Token 不能为空！")
        sys.exit(1)

    # 是否中国版
    is_china = input("是否使用印象笔记中国版（Yinxiang）？(y/n，默认 y): ").strip().lower()
    backend_flag = "--backend china" if is_china in ['y', '', 'yes'] else ""

    # 输出目录
    default_dir = os.path.join(os.path.expanduser("~"), "Evernote_Enex_Export")
    output_dir = input(f"请输入导出目录（回车使用默认: {default_dir}）: ").strip()
    if not output_dir:
        output_dir = default_dir
    os.makedirs(output_dir, exist_ok=True)

    print("\n开始初始化数据库...")
    init_cmd = f"evernote-backup init-db -t \"{token}\" {backend_flag}"
    run_command(init_cmd)

    print("\n开始同步所有笔记（首次可能需要较长时间，请耐心等待）...")
    run_command("evernote-backup sync")

    print(f"\n开始导出 .enex 文件到: {output_dir}")
    export_cmd = f"evernote-backup export \"{output_dir}\""
    run_command(export_cmd)

    print("\n导出完成！")
    print(f"文件保存在: {output_dir}")
    print("每个笔记本会生成一个独立的 .enex 文件，可直接用 Obsidian Importer 导入。")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n操作已取消。")
        sys.exit(1)
    except Exception as e:
        print(f"\n发生错误: {e}")
        sys.exit(1)