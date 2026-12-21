def copy_binary(src, dst):
    with open(src, "rb") as f1:
        data = f1.read()
    with open(dst, "wb") as f2:
        f2.write(data)

    import os
    size1 = os.path.getsize(src)
    size2 = os.path.getsize(dst)
    print(f"原文件大小：{size1} 字节")
    print(f"副本大小：{size2} 字节")
    print("大小一致，复制成功" if size1 == size2 else "大小不一致")

# 换成自己的图片路径
copy_binary("test.jpg", "test_copy.jpg")
