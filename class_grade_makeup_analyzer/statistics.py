from collections import defaultdict

def analyze_courses(grades):
    """
    按课程分析成绩
    
    Args:
        grades: 有效成绩列表，每个元素包含：课程名、总评成绩等
        
    Returns:
        dict: 键为课程名，值为统计信息字典
        统计信息包含：平均分、最高分、最低分、总人数、不及格人数
    """
    course_stats = defaultdict(lambda: {'grades': [], 'total': 0, 'failed': 0})
    
    for row in grades:
        course = row['课程名']
        total_grade = row['总评成绩']
        
        course_stats[course]['grades'].append(total_grade)
        course_stats[course]['total'] += 1
        if total_grade < 60:
            course_stats[course]['failed'] += 1
    
    results = {}
    for course, stats in course_stats.items():
        grades_list = stats['grades']
        results[course] = {
            '平均分': sum(grades_list) / len(grades_list),
            '最高分': max(grades_list),
            '最低分': min(grades_list),
            '总人数': stats['total'],
            '不及格人数': stats['failed']
        }
    
    return results

def print_analysis(course_stats):
    """
    打印课程统计分析结果到控制台
    
    Args:
        course_stats: analyze_courses 返回的统计信息字典
    """
    print("\n" + "="*80)
    print("课程成绩统计分析")
    print("="*80)
    
    for course, stats in course_stats.items():
        print(f"\n【{course}】")
        print(f"  平均分: {stats['平均分']:.2f}")
        print(f"  最高分: {stats['最高分']:.2f}")
        print(f"  最低分: {stats['最低分']:.2f}")
        print(f"  总人数: {stats['总人数']}")
        print(f"  不及格人数: {stats['不及格人数']}")
        if stats['总人数'] > 0:
            pass_rate = (stats['总人数'] - stats['不及格人数']) / stats['总人数'] * 100
            print(f"  及格率: {pass_rate:.2f}%")
    
    print("\n" + "="*80)