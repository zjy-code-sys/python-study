class ScoreError(Exception):
    """自定义成绩异常"""
    pass


def check_score(score):
    if score < 0 or score > 100:
        raise ScoreError(f"成绩 {score} 超出 0~100 范围")
    return True


try:
    check_score(120)
except ScoreError as e:
    print("捕获自定义异常：", e)
else:
    print("成绩合法，无异常")
finally:
    print("finally 块：无论是否异常都会执行")
