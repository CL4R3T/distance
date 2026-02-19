import math


def lonlat_to_cartesian(lon_deg, lat_deg, R=1.0):
    """
    经度 lon_deg (-180, 180)，纬度 lat_deg (-90, 90)，单位：度
    转为球面半径为 R 的三维直角坐标 (x, y, z)
    """
    lon = math.radians(lon_deg)
    lat = math.radians(lat_deg)
    x = R * math.cos(lat) * math.cos(lon)
    y = R * math.cos(lat) * math.sin(lon)
    z = R * math.sin(lat)
    return (x, y, z)


def parse_angle(text):
    """
    解析角度字符串：
    - 如果包含英文逗号","，视为“度,分”形式，例如 "120,30" 表示 120°30'
    - 否则按小数形式解析，单位为度，例如 "120.5"
    返回值单位：度（float）
    """
    s = text.strip()
    if "," in s:
        # 度分形式，考虑可能的正负号
        sign = -1.0 if s.lstrip().startswith("-") else 1.0
        core = s.lstrip("+-")
        deg_str, min_str = core.split(",", 1)
        deg = float(deg_str)
        minute = float(min_str)
        angle_abs = abs(deg) + minute / 60.0
        return sign * angle_abs
    else:
        # 直接按小数度解析
        return float(s)


def center_to_chord_distance(p1, p2, R=1.0):
    """
    p1, p2 为 (lon_deg, lat_deg)
    返回连接这两点的弦到球心的距离（弦心距）
    """
    # 转为三维坐标（单位球）
    x1, y1, z1 = lonlat_to_cartesian(p1[0], p1[1], R=R)
    x2, y2, z2 = lonlat_to_cartesian(p2[0], p2[1], R=R)

    # 向量点积和模长
    dot = x1 * x2 + y1 * y2 + z1 * z2
    # 由于都在半径为 R 的球面上，|p1| = |p2| = R
    cos_theta = dot / (R * R)

    # 数值误差修正，避免 cos_theta 略超出 [-1, 1]
    cos_theta = max(-1.0, min(1.0, cos_theta))

    theta = math.acos(cos_theta)

    # 球心到弦的距离 d = R * cos(theta/2)
    d = R * math.cos(theta / 2.0)
    return d


if __name__ == "__main__":
    # 这里默认单位球 R=1，如有实际半径，修改下面 R 即可
    R = 63.71

    print("请输入第一个点的经纬度（单位：度）")
    lon1 = parse_angle(input("经度 lon1 (-180~180)，可为度分(如 120,30) 或小数度(如 120.5): "))
    lat1 = parse_angle(input("纬度 lat1 (-90~90)，可为度分(如 30,15) 或小数度(如 30.25): "))

    print("请输入第二个点的经纬度（单位：度）")
    lon2 = parse_angle(input("经度 lon2 (-180~180)，可为度分(如 120,30) 或小数度(如 120.5): "))
    lat2 = parse_angle(input("纬度 lat2 (-90~90)，可为度分(如 30,15) 或小数度(如 30.25): "))

    d = center_to_chord_distance((lon1, lat1), (lon2, lat2), R=R)
    print(f"连接这两点的弦离球心的距离为: {d}")