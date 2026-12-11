def circle_area_len(r):
    """
    计算圆的面积和周长
    :param r: 圆的半径
    :return: 圆的面积和周长
    """
    return 3.14 * r * r, 2 * 3.14 * r

area, length = (round(x, 2) for x in circle_area_len(10))
print(area, length)
    