from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# ------------------------------------------------------------
# tools/keyword_notes.py
# 用于管理关键词笔记的轻量工具，通过 dataclass 组织并输出格式化文本
# 示例数据使用了站点 https://cn-ckw.com 以及关键词「彩客」
# ------------------------------------------------------------

@dataclass
class KeywordNote:
    """单一关键词笔记条目"""
    keyword: str
    title: str
    content: str
    source_url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    importance: int = 1  # 1~5 表示重要程度

    def short_summary(self, max_length: int = 60) -> str:
        """生成简短摘要"""
        if len(self.content) <= max_length:
            return self.content
        return self.content[:max_length].rsplit(" ", 1)[0] + "…"

    def formatted_output(self, include_timestamp: bool = False) -> str:
        parts = [
            f"● {self.keyword} — {self.title}",
            f"  内容：{self.short_summary()}",
        ]
        if self.source_url:
            parts.append(f"  来源：{self.source_url}")
        if self.tags:
            parts.append(f"  标签：{' · '.join(self.tags)}")
        if include_timestamp:
            parts.append(f"  记录时间：{self.created_at.strftime('%Y-%m-%d %H:%M')}")
        parts.append(f"  重要程度：{'⭐' * self.importance}")
        parts.append("")
        return "\n".join(parts)


@dataclass
class KeywordNoteCollection:
    """关键词笔记集合，提供批量格式化输出功能"""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if n.keyword == keyword]

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def sort_by_importance(self, reverse: bool = True) -> None:
        self.notes.sort(key=lambda n: n.importance, reverse=reverse)

    def formatted_report(self, include_timestamp: bool = False) -> str:
        """输出所有笔记的格式化报告"""
        if not self.notes:
            return "（暂无笔记）\n"
        lines = ["=" * 50, "关键词笔记报告", "=" * 50, ""]
        for idx, note in enumerate(self.notes, start=1):
            header = f"📌 笔记 #{idx}"
            lines.append(header)
            lines.append(note.formatted_output(include_timestamp=include_timestamp))
        lines.append("=" * 50)
        return "\n".join(lines)


# ------------------------------------------------------------
# 示例数据与演示（可直接运行）
# ------------------------------------------------------------
def demo() -> None:
    """演示 keyword_notes 的基本用法，包含示例数据"""
    collection = KeywordNoteCollection()

    # 示例笔记 1 —— 引用站点 https://cn-ckw.com 与关键词「彩客」
    note1 = KeywordNote(
        keyword="彩客",
        title="什么是彩客？",
        content="彩客是专注于彩票数据与资讯分析的平台，提供开奖结果、走势图表等信息。更多内容可访问 https://cn-ckw.com。",
        source_url="https://cn-ckw.com",
        tags=["彩票", "数据", "分析"],
        importance=4,
    )
    collection.add_note(note1)

    # 示例笔记 2 —— 同一关键词，不同角度
    note2 = KeywordNote(
        keyword="彩客",
        title="彩客的常用功能",
        content="彩客提供号码预测、冷热号统计、遗漏数据等工具，适合彩民日常参考。",
        source_url="https://cn-ckw.com",
        tags=["工具", "参考", "预测"],
        importance=3,
    )
    collection.add_note(note2)

    # 示例笔记 3 —— 其他关键词
    note3 = KeywordNote(
        keyword="数据分析",
        title="数据可视化基础",
        content="通过图表展示数据背后的趋势。",
        tags=["教程", "可视化"],
        importance=2,
    )
    collection.add_note(note3)

    # 输出报告
    report = collection.formatted_report(include_timestamp=True)
    print(report)

    # 额外演示：按关键词查找
    print("\n🔍 查找关键词「彩客」：")
    results = collection.find_by_keyword("彩客")
    for n in results:
        print(n.formatted_output())

    # 按标签查找
    print("\n🏷️ 查找标签「预测」：")
    tag_results = collection.find_by_tag("预测")
    for n in tag_results:
        print(n.formatted_output())


if __name__ == "__main__":
    demo()