#!/usr/bin/env python3
"""
班级成绩分析工具测试脚本

测试内容：
1. 有效数据：不会生成 invalid_records.csv
2. 含无效数据：会生成 invalid_records.csv
3. 课程统计数据正确性
4. 补考名单正确性
"""

import os
import sys
import csv
import tempfile
import shutil

# 确保能导入同目录下的模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_reader import read_grades, validate_grade
from statistics import analyze_courses
from file_exporter import (
    delete_file_if_exists,
    export_invalid_records,
    export_course_statistics,
    generate_makeup_list
)

# 测试数据文件
VALID_DATA_FILE = "grades.csv"
INVALID_DATA_FILE = "test_grades.csv"

# 输出文件
MAKEUP_FILE = "补考名单.csv"
INVALID_FILE = "invalid_records.csv"
STATS_FILE = "course_statistics.csv"

def cleanup_output_files():
    """清理所有输出文件"""
    for f in [MAKEUP_FILE, INVALID_FILE, STATS_FILE]:
        delete_file_if_exists(f)

def test_validate_grade():
    """测试成绩校验函数"""
    print("\n" + "="*60)
    print("测试1: 成绩校验函数 validate_grade()")
    print("="*60)
    
    test_cases = [
        ("85", "平时成绩", (True, None)),
        ("100", "期末成绩", (True, None)),
        ("0", "平时成绩", (True, None)),
        ("", "平时成绩", (False, "平时成绩为空")),
        ("  ", "期末成绩", (False, "期末成绩为空")),
        ("abc", "平时成绩", (False, "平时成绩不是有效数字")),
        ("-10", "期末成绩", (False, "期末成绩为负数")),
        ("105", "平时成绩", (False, "平时成绩超过100分")),
        ("99.5", "期末成绩", (True, None)),
    ]
    
    all_passed = True
    for value, field_name, expected in test_cases:
        result = validate_grade(value, field_name)
        status = "✓" if result == expected else "✗"
        if result != expected:
            all_passed = False
        print(f"  {status} validate_grade({repr(value)}, {repr(field_name)})")
        if result != expected:
            print(f"      期望: {expected}")
            print(f"      实际: {result}")
    
    print(f"\n  测试结果: {'全部通过' if all_passed else '存在失败'}")
    return all_passed

def test_valid_data_no_invalid_file():
    """测试有效数据不会生成 invalid_records.csv"""
    print("\n" + "="*60)
    print("测试2: 有效数据 -> 不生成 invalid_records.csv")
    print("="*60)
    
    if not os.path.exists(VALID_DATA_FILE):
        print(f"  ✗ 测试数据文件不存在: {VALID_DATA_FILE}")
        return False
    
    cleanup_output_files()
    
    # 运行分析
    valid_grades, invalid_records = read_grades(VALID_DATA_FILE)
    
    print(f"  有效记录数: {len(valid_grades)}")
    print(f"  无效记录数: {len(invalid_records)}")
    
    # 导出文件
    if invalid_records:
        export_invalid_records(invalid_records, INVALID_FILE)
    else:
        delete_file_if_exists(INVALID_FILE)
    
    if valid_grades:
        course_stats = analyze_courses(valid_grades)
        export_course_statistics(course_stats, STATS_FILE)
        generate_makeup_list(valid_grades, MAKEUP_FILE)
    
    # 检查文件
    invalid_file_exists = os.path.exists(INVALID_FILE)
    stats_file_exists = os.path.exists(STATS_FILE)
    makeup_file_exists = os.path.exists(MAKEUP_FILE)
    
    print(f"\n  文件检查:")
    print(f"    invalid_records.csv 存在: {invalid_file_exists} (期望: False)")
    print(f"    course_statistics.csv 存在: {stats_file_exists} (期望: True)")
    print(f"    补考名单.csv 存在: {makeup_file_exists} (期望: True)")
    
    all_passed = (not invalid_file_exists) and stats_file_exists and makeup_file_exists
    print(f"\n  测试结果: {'全部通过' if all_passed else '存在失败'}")
    return all_passed

def test_invalid_data_generates_invalid_file():
    """测试含无效数据时会生成 invalid_records.csv"""
    print("\n" + "="*60)
    print("测试3: 含无效数据 -> 生成 invalid_records.csv")
    print("="*60)
    
    if not os.path.exists(INVALID_DATA_FILE):
        print(f"  ✗ 测试数据文件不存在: {INVALID_DATA_FILE}")
        return False
    
    cleanup_output_files()
    
    # 运行分析
    valid_grades, invalid_records = read_grades(INVALID_DATA_FILE)
    
    print(f"  有效记录数: {len(valid_grades)}")
    print(f"  无效记录数: {len(invalid_records)}")
    
    # 导出文件
    if invalid_records:
        export_invalid_records(invalid_records, INVALID_FILE)
    else:
        delete_file_if_exists(INVALID_FILE)
    
    if valid_grades:
        course_stats = analyze_courses(valid_grades)
        export_course_statistics(course_stats, STATS_FILE)
        generate_makeup_list(valid_grades, MAKEUP_FILE)
    
    # 检查文件
    invalid_file_exists = os.path.exists(INVALID_FILE)
    stats_file_exists = os.path.exists(STATS_FILE)
    makeup_file_exists = os.path.exists(MAKEUP_FILE)
    
    print(f"\n  文件检查:")
    print(f"    invalid_records.csv 存在: {invalid_file_exists} (期望: True)")
    print(f"    course_statistics.csv 存在: {stats_file_exists} (期望: True)")
    print(f"    补考名单.csv 存在: {makeup_file_exists} (期望: True)")
    
    # 检查 invalid_records.csv 内容
    if invalid_file_exists:
        with open(INVALID_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            records = list(reader)
        print(f"\n  invalid_records.csv 内容检查:")
        print(f"    记录数: {len(records)} (期望: {len(invalid_records)})")
        print(f"    字段: {list(records[0].keys()) if records else '空'}")
    
    all_passed = invalid_file_exists and stats_file_exists and makeup_file_exists
    print(f"\n  测试结果: {'全部通过' if all_passed else '存在失败'}")
    return all_passed

def test_course_statistics_correctness():
    """测试课程统计数据的正确性"""
    print("\n" + "="*60)
    print("测试4: 课程统计数据正确性")
    print("="*60)
    
    # 创建临时测试数据
    test_data = """姓名,学号,课程名,平时成绩,期末成绩
学生A,001,数学,100,100
学生B,002,数学,80,80
学生C,003,数学,50,50
学生D,004,英语,90,90
学生E,005,英语,70,70
"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write(test_data)
        temp_file = f.name
    
    try:
        valid_grades, invalid_records = read_grades(temp_file)
        course_stats = analyze_courses(valid_grades)
        
        print(f"  课程数: {len(course_stats)}")
        
        # 验证数学课程
        math_stats = course_stats.get('数学', {})
        # 学生A: 100*0.4 + 100*0.6 = 100
        # 学生B: 80*0.4 + 80*0.6 = 80
        # 学生C: 50*0.4 + 50*0.6 = 50 (不及格)
        # 平均分: (100 + 80 + 50) / 3 = 76.67
        # 不及格人数: 1
        
        print(f"\n  数学课程统计:")
        print(f"    人数: {math_stats.get('总人数')} (期望: 3)")
        print(f"    平均分: {math_stats.get('平均分', 0):.2f} (期望: 76.67)")
        print(f"    最高分: {math_stats.get('最高分', 0)} (期望: 100)")
        print(f"    最低分: {math_stats.get('最低分', 0)} (期望: 50)")
        print(f"    不及格人数: {math_stats.get('不及格人数')} (期望: 1)")
        
        # 验证英语课程
        english_stats = course_stats.get('英语', {})
        # 学生D: 90*0.4 + 90*0.6 = 90
        # 学生E: 70*0.4 + 70*0.6 = 70
        # 平均分: (90 + 70) / 2 = 80
        # 不及格人数: 0
        
        print(f"\n  英语课程统计:")
        print(f"    人数: {english_stats.get('总人数')} (期望: 2)")
        print(f"    平均分: {english_stats.get('平均分', 0):.2f} (期望: 80.00)")
        print(f"    最高分: {english_stats.get('最高分', 0)} (期望: 90)")
        print(f"    最低分: {english_stats.get('最低分', 0)} (期望: 70)")
        print(f"    不及格人数: {english_stats.get('不及格人数')} (期望: 0)")
        
        all_passed = (
            math_stats.get('总人数') == 3 and
            abs(math_stats.get('平均分', 0) - 76.67) < 0.1 and
            math_stats.get('最高分') == 100 and
            math_stats.get('最低分') == 50 and
            math_stats.get('不及格人数') == 1 and
            english_stats.get('总人数') == 2 and
            english_stats.get('平均分') == 80 and
            english_stats.get('不及格人数') == 0
        )
        
        print(f"\n  测试结果: {'全部通过' if all_passed else '存在失败'}")
        return all_passed
        
    finally:
        os.unlink(temp_file)

def test_makeup_list_correctness():
    """测试补考名单的正确性"""
    print("\n" + "="*60)
    print("测试5: 补考名单正确性")
    print("="*60)
    
    # 创建临时测试数据
    test_data = """姓名,学号,课程名,平时成绩,期末成绩
及格生,001,数学,80,80
补考生,002,数学,50,50
及格生2,003,英语,90,90
补考生2,004,英语,55,55
"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write(test_data)
        temp_file = f.name
    
    try:
        valid_grades, invalid_records = read_grades(temp_file)
        
        # 计算应该补考的人数
        # 补考生: 50*0.4 + 50*0.6 = 50 < 60 → 补考
        # 补考生2: 55*0.4 + 55*0.6 = 55 < 60 → 补考
        # 共2人需要补考
        
        # 生成补考名单到临时文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            temp_makeup_file = f.name
        
        try:
            makeup_count = generate_makeup_list(valid_grades, temp_makeup_file)
            
            print(f"  需要补考人数: {makeup_count} (期望: 2)")
            
            # 读取生成的补考名单
            if os.path.exists(temp_makeup_file) and os.path.getsize(temp_makeup_file) > 0:
                with open(temp_makeup_file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    makeup_list = list(reader)
                
                print(f"\n  补考名单内容:")
                for row in makeup_list:
                    print(f"    - {row['姓名']} ({row['课程名']}): 总评 {row['总评成绩']}")
            
            all_passed = makeup_count == 2
            print(f"\n  测试结果: {'全部通过' if all_passed else '存在失败'}")
            return all_passed
            
        finally:
            if os.path.exists(temp_makeup_file):
                os.unlink(temp_makeup_file)
        
    finally:
        os.unlink(temp_file)

def main():
    """运行所有测试"""
    print("\n" + "#"*60)
    print("# 班级成绩分析工具 - 单元测试")
    print("#"*60)
    
    test_results = []
    
    test_results.append(("成绩校验函数", test_validate_grade()))
    test_results.append(("有效数据不生成invalid_records.csv", test_valid_data_no_invalid_file()))
    test_results.append(("含无效数据生成invalid_records.csv", test_invalid_data_generates_invalid_file()))
    test_results.append(("课程统计数据正确性", test_course_statistics_correctness()))
    test_results.append(("补考名单正确性", test_makeup_list_correctness()))
    
    # 清理
    cleanup_output_files()
    
    # 汇总
    print("\n" + "#"*60)
    print("# 测试汇总")
    print("#"*60)
    
    passed_count = sum(1 for _, result in test_results if result)
    total_count = len(test_results)
    
    for test_name, result in test_results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {status}: {test_name}")
    
    print(f"\n  总计: {passed_count}/{total_count} 测试通过")
    
    if passed_count == total_count:
        print("\n  ✨ 所有测试通过！")
        return 0
    else:
        print("\n  ❌ 部分测试失败，请检查代码")
        return 1

if __name__ == "__main__":
    sys.exit(main())