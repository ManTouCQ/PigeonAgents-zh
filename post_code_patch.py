# -*- coding: utf-8 -*-
"""Pigeon Agents 第二阶段：修补运行时构造的界面标签（不依赖在线资讯）。

这些标签不是以完整明文存在于 .rdata 字符串池，而是 Rust/LLVM 在代码里用
movabs / mov dword 等立即数在堆上拼出来的（例如 "Scroll wheel" 由
"Scroll w" + "heel" 拼成）。这里直接改写 .text 中的立即数字节；总字节
长度保持不变（中文不足部分补 ASCII 空格），不改变任何指令长度或逻辑。

运行顺序：先跑上游 patch.py，再跑本脚本；本脚本只操作已打补丁的 pigeon.exe。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GAME_DIR = os.environ.get("PIGEON_GAME_DIR") or os.path.join(HERE, "game")


def pad(zh: str, n: int) -> bytes:
    b = zh.encode("utf-8")
    if len(b) > n:
        raise ValueError(f"{zh!r} -> {len(b)} bytes > {n}")
    return b + b" " * (n - len(b))


def main() -> None:
    game_dir = sys.argv[1] if len(sys.argv) > 1 else GAME_DIR
    exe = os.path.join(game_dir, "pigeon.exe")
    data = bytearray(open(exe, "rb").read())

    def put(off: int, old: bytes, new: bytes) -> None:
        if len(old) != len(new):
            raise ValueError("length mismatch")
        if bytes(data[off:off + len(old)]) != old:
            raise RuntimeError(f"offset {hex(off)} expected {old!r}, got {bytes(data[off:off+len(old)])!r}")
        data[off:off + len(old)] = new

    # ---- 运行时在堆上拼接的标签（改 .text 立即数） ----
    # Scroll wheel (12) -> 滚轮
    n = pad("滚轮", 12)
    put(0x21CCD5A, b"Scroll w", n[0:8])
    put(0x21CCD68, b"heel", n[8:12])

    # Keyboard layout (15) -> 键盘布局
    n = pad("键盘布局", 15)
    put(0x21CB98A, b"d layout", n[7:15])
    put(0x21CB998, b"Keyboard", n[0:8])

    # Key or mouse (12) -> 键鼠
    n = pad("键鼠", 12)
    put(0x21CBC74, b"Key or m", n[0:8])
    put(0x21CBC82, b"ouse", n[8:12])

    # Gamepad (7) -> 手柄
    n = pad("手柄", 7)
    put(0x21CBD7B, b"epad", n[3:7])
    put(0x21CBD81, b"Game", n[0:4])

    # Your name (9) -> 昵称
    n = pad("昵称", 9)
    put(0x21CC701, b"Your nam", n[0:8])
    put(0x21CC70F, b"e", n[8:9])

    # What you wear (13) -> 你的装扮
    n = pad("你的装扮", 13)
    put(0x1E6741E, b"you wear", n[5:13])
    put(0x1E6742C, b"What you", n[0:8])

    # How you look (12) -> 你的外观
    n = pad("你的外观", 12)
    put(0x1E690CD, b"How you ", n[0:8])
    put(0x1E690DB, b"look", n[8:12])

    # Quality (7) -> 品质
    n = pad("品质", 7)
    put(0x20A8569, b"lity", n[3:7])
    put(0x20A856F, b"Qual", n[0:4])

    # Coming soon (11) -> 待推出
    n = pad("待推出", 11)
    put(0x21A5F9C, b"Coming s", n[0:8])
    put(0x21A5FAB, b"soon", n[7:11])

    # ---- 静态副本：上游没有覆盖/被边界条件跳过的标签 ----
    put(0x2BFB935, b"borderless", pad("无边框", 10))
    put(0x2D29088, b"Esc cancels, Backspace clears", pad("Esc取消，退格清除", 29))
    put(0x2D40973, b"D-pad Up", pad("上键", 8))
    put(0x2D4097B, b"D-pad Down", pad("十字下", 10))
    put(0x2D40985, b"D-pad Left", pad("十字左", 10))
    put(0x2D4098F, b"D-pad Right", pad("十字右", 11))

    # 武器显示名列表中多处重复的 revolver 词条；只改这种完整列表里的副本，
    # 不碰 `revolver_damage` / `revolver:` 等内部配置键。
    rev = pad("左轮", 8)
    start = 0
    nrev = 0
    while True:
        i = data.find(b"revolvermachine gun", start)
        if i < 0:
            break
        data[i:i + 8] = rev
        nrev += 1
        start = i + 8
    if nrev == 0:
        raise RuntimeError("未找到武器显示名列表中的 revolver")

    open(exe, "wb").write(data)
    print(f"post_code_patch: 已写入 {exe}（revolver 显示名 {nrev} 处）")


if __name__ == "__main__":
    main()
