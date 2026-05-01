#!/usr/bin/env python3
"""
班级成绩分析工具
"""

import sys
from data_reader import read_grades
from statistics import analyze_courses, print_analysis
from file_exporter import (
    delete_file_if_exists,
    export_invalid_records,
    export_course_statistics,
    generate_makeup_list
)

MAKEUP_OUTPUT_FILE = "补考名单.csv"
INVALID_OUTPUT_FILE = "invalid_records.csv"
STATS_OUTPUT_FILE = "course_statistics.csv"

def main():
    """主函数：负责串流程"""
    
    if len(sys.argv) < 2:
        print("用法: python grade_analyzer.py <成绩数据CSV文件>")
        print("示例: python grade_analyzer.py grades.csv")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    try:
        print(f"正在读取成绩数据: {input_file}")
        valid_grades, invalid_records = read_grades(input_file)
        print(f"成功读取 {len(valid_grades)} 条有效成绩记录")
        print(f"发现 {len(invalid_records)} 条无效记录")
        
        if invalid_records:
            print("\n正在导出无效记录...")
            invalid_count = export_invalid_records(invalid_records, INVALID_OUTPUT_FILE)
            print(f"无效记录已导出: {INVALID_OUTPUT_FILE}")
            print(f"共 {invalid_count} 条无效记录")
        else:
            if delete_file_if_exists(INVALID_OUTPUT_FILE):
                print(f"\n已清理旧的无效记录文件: {INVALID_OUTPUT_FILE}")
        
        if valid_grades:
            print("\n正在分析成绩数据...")
            course_stats = analyze_courses(valid_grades)
            
            print_analysis(course_stats)
            
            print(f"\n正在导出课程统计...")
            stats_count = export_course_statistics(course_stats, STATS_OUTPUT_FILE)
            print(f"课程统计已导出: {STATS_OUTPUT_FILE}")
            print(f"共 {stats_count} 门课程")
            
            print(f"\n正在生成补考名单...")
            makeup_count = generate_makeup_list(valid_grades, MAKEUP_OUTPUT_FILE)
            print(f"补考名单已生成: {MAKEUP_OUTPUT_FILE}")
            print(f"共有 {makeup_count} 人需要补考")
        else:
            print("\n警告: 没有有效成绩记录，无法进行统计分析")
            delete_file_if_exists(STATS_OUTPUT_FILE)
            delete_file_if_exists(MAKEUP_OUTPUT_FILE)
        
    except FileNotFoundError:
        print(f"错误: 找不到文件 '{input_file}'")
        sys.exit(1)
    except KeyError as e:
        print(f"错误: CSV文件缺少必要的字段: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()