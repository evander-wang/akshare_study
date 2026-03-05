"""
简单的 AkShare 使用示例
演示如何获取和展示金融数据
"""
import akshare as ak
import pandas as pd


def demo_china_central_bank():
    """示例：获取中国央行利率数据"""
    print("=" * 60)
    print("示例1: 获取中国央行利率决议")
    print("=" * 60)

    # 获取数据
    df = ak.macro_bank_china_interest_rate()

    # 显示最近10次决议
    print("\n最近10次中国央行利率决议:")
    print(df.tail(10))

    # 数据分析
    print(f"\n数据统计:")
    print(f"- 总记录数: {len(df)}")
    print(f"- 时间范围: {df['日期'].min()} 至 {df['日期'].max()}")
    print(f"- 最新利率: {df['今值'].iloc[-1]}%")

    return df


def demo_usa_fed():
    """示例：获取美联储利率数据"""
    print("\n" + "=" * 60)
    print("示例2: 获取美联储利率决议")
    print("=" * 60)

    # 获取数据
    df = ak.macro_bank_usa_interest_rate()

    # 显示最近10次决议
    print("\n最近10次美联储利率决议:")
    print(df.tail(10))

    # 数据分析
    print(f"\n数据统计:")
    print(f"- 总记录数: {len(df)}")
    print(f"- 时间范围: {df['日期'].min()} 至 {df['日期'].max()}")
    print(f"- 最新利率: {df['今值'].iloc[-1]}%")

    return df


def demo_lpr():
    """示例：获取LPR数据"""
    print("\n" + "=" * 60)
    print("示例3: 获取中国LPR数据")
    print("=" * 60)

    # 获取数据
    df = ak.macro_china_lpr()

    # 显示最近20条数据
    print("\n最近20条LPR数据:")
    print(df.tail(20))

    # 数据分析
    print(f"\n数据统计:")
    print(f"- 总记录数: {len(df)}")
    print(f"- 最新1年期LPR: {df['LPR1Y'].iloc[-1]}%")
    print(f"- 最新5年期LPR: {df['LPR5Y'].iloc[-1]}%")

    return df


def demo_gdp():
    """示例：获取GDP数据"""
    print("\n" + "=" * 60)
    print("示例4: 获取中国GDP数据")
    print("=" * 60)

    # 获取数据
    df = ak.macro_china_gdp()

    # 显示最近10个季度的GDP数据
    print("\n最近10个季度GDP数据:")
    print(df.head(10))

    # 数据分析
    print(f"\n数据统计:")
    print(f"- 总记录数: {len(df)}")
    print(f"- 最新GDP: {df['国内生产总值-绝对值'].iloc[0]} 亿元")
    print(f"- 同比增长: {df['国内生产总值-同比增长'].iloc[0]}%")

    return df


def compare_rates():
    """示例：比较中美利率"""
    print("\n" + "=" * 60)
    print("示例5: 中美利率对比")
    print("=" * 60)

    # 获取数据
    china_df = ak.macro_bank_china_interest_rate()
    usa_df = ak.macro_bank_usa_interest_rate()

    # 获取最新利率
    china_rate = china_df['今值'].iloc[-1]
    usa_rate = usa_df['今值'].iloc[-1]

    print(f"\n最新利率对比:")
    print(f"- 中国央行利率: {china_rate}%")
    print(f"- 美联储利率: {usa_rate}%")
    print(f"- 利差: {abs(china_rate - usa_rate):.2f}%")

    if china_rate > usa_rate:
        print(f"✓ 中国利率高于美国 {abs(china_rate - usa_rate):.2f} 个百分点")
    else:
        print(f"✓ 美国利率高于中国 {abs(china_rate - usa_rate):.2f} 个百分点")


def main():
    """主函数"""
    print("\n" + "🚀" * 30)
    print("AkShare 金融数据获取 - 简单示例")
    print("🚀" * 30 + "\n")

    # 运行所有示例
    try:
        demo_china_central_bank()
        demo_usa_fed()
        demo_lpr()
        demo_gdp()
        compare_rates()

        print("\n" + "=" * 60)
        print("✅ 所有示例运行完成！")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ 运行出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
