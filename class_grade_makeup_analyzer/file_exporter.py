import csv
import os

def delete_file_if_exists(file_path):
    """
    如果文件存在则删除
    
    Args:
        file_path: 文件路径
        
    Returns:
        bool: 是否成功删除了文件
    """
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
            return True
        except Exception:
            return False
    return False

def export_invalid_records(invalid_records, output_file):
    """
    导出无效记录到CSV文件
    
    Args:
        invalid_records: 无效记录列表
        output_file: 输出文件路径
        
    Returns:
        int: 导出的记录数量（如果没有记录则返回0）
    """
    if not invalid_records:
        return 0
    
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        fieldnames = ['行号', '姓名', '学号', '课程名', '平时成绩', '期末成绩', '错误原因']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in invalid_records:
            writer.writerow(record)
    
    return len(invalid_records)

def export_course_statistics(course_stats, output_file):
    """
    导出课程统计到CSV文件
    
    Args:
        course_stats: analyze_courses 返回的统计信息字典
        output_file: 输出文件路径
        
    Returns:
        int: 导出的课程数量（如果没有统计数据则返回0）
    """
    if not course_stats:
        return 0
    
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        fieldnames = ['课程名', '人数', '平均分', '最高分', '最低分', '不及格人数', '及格率(%)']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        
        for course, stats in course_stats.items():
            pass_rate = 0.0
            if stats['总人数'] > 0:
                pass_rate = (stats['总人数'] - stats['不及格人数']) / stats['总人数'] * 100
            
            writer.writerow({
                '课程名': course,
                '人数': stats['总人数'],
                '平均分': round(stats['平均分'], 2),
                '最高分': round(stats['最高分'], 2),
                '最低分': round(stats['最低分'], 2),
                '不及格人数': stats['不及格人数'],
                '及格率(%)': round(pass_rate, 2)
            })
    
    return len(course_stats)

def generate_makeup_list(grades, output_file):
    """
    生成补考名单（总评成绩<60分的学生）
    
    Args:
        grades: 有效成绩列表
        output_file: 输出文件路径
        
    Returns:
        int: 需要补考的人数
    """
    makeup_list = [row for row in grades if row['总评成绩'] < 60]
    
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        if makeup_list:
            fieldnames = ['姓名', '学号', '课程名', '平时成绩', '期末成绩', '总评成绩']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for row in makeup_list:
                writer.writerow({
                    '姓名': row['姓名'],
                    '学号': row['学号'],
                    '课程名': row['课程名'],
                    '平时成绩': row['平时成绩'],
                    '期末成绩': row['期末成绩'],
                    '总评成绩': round(row['总评成绩'], 2)
                })
    return len(makeup_list)