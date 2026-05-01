import csv

def validate_grade(value, field_name):
    """校验成绩是否有效，返回 (是否有效, 错误信息)"""
    if value is None or value.strip() == '':
        return False, f"{field_name}为空"
    
    try:
        grade = float(value)
    except ValueError:
        return False, f"{field_name}不是有效数字"
    
    if grade < 0:
        return False, f"{field_name}为负数"
    if grade > 100:
        return False, f"{field_name}超过100分"
    
    return True, None

def read_grades(file_path):
    """
    读取成绩数据并进行校验
    
    Args:
        file_path: CSV文件路径
        
    Returns:
        tuple: (有效成绩列表, 无效记录列表)
        有效成绩列表中的每个元素包含：姓名、学号、课程名、平时成绩(浮点数)、期末成绩(浮点数)、总评成绩(浮点数)
        无效记录列表中的每个元素包含：行号、姓名、学号、课程名、平时成绩(原始值)、期末成绩(原始值)、错误原因
    """
    valid_grades = []
    invalid_records = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        line_number = 1  # 从1开始，第一行是表头
        
        for row in reader:
            line_number += 1
            errors = []
            
            regular_score = row.get('平时成绩', '')
            final_score = row.get('期末成绩', '')
            
            is_valid_regular, error_regular = validate_grade(regular_score, '平时成绩')
            is_valid_final, error_final = validate_grade(final_score, '期末成绩')
            
            if not is_valid_regular:
                errors.append(error_regular)
            if not is_valid_final:
                errors.append(error_final)
            
            if errors:
                invalid_records.append({
                    '行号': line_number,
                    '姓名': row.get('姓名', ''),
                    '学号': row.get('学号', ''),
                    '课程名': row.get('课程名', ''),
                    '平时成绩': regular_score,
                    '期末成绩': final_score,
                    '错误原因': '; '.join(errors)
                })
            else:
                row['平时成绩'] = float(regular_score)
                row['期末成绩'] = float(final_score)
                row['总评成绩'] = row['平时成绩'] * 0.4 + row['期末成绩'] * 0.6
                valid_grades.append(row)
    
    return valid_grades, invalid_records