from math import pi

def rectangle_area(length, width):
    """คำนวณพื้นที่สี่เหลี่ยมผืนผ้า"""
    return length * width

def triangle_area(base, height):
    """คำนวณพื้นที่สามเหลี่ยม"""
    return 0.5 * base * height

def circle_area(radius):
    """คำนวณพื้นที่วงกลม"""
    return pi * (radius ** 2)

def parallelogram_area(base, height):
    """คำนวณพื้นที่สี่เหลี่ยมด้านขนาน"""
    return base * height

def trapezoid_area(base1, base2, height):
    """คำนวณพื้นที่รูปสี่เหลี่ยมคางหมู"""
    return 0.5 * (base1 + base2) * height

def rhombus_area(diagonal1, diagonal2):
    """คำนวณพื้นที่สี่เหลี่ยมขนมเปียกปูน"""
    return 0.5 * diagonal1 * diagonal2

def ellipse_area(semi_major_axis, semi_minor_axis):
    """คำนวณพื้นที่วงรี"""
    return pi * semi_major_axis * semi_minor_axis


