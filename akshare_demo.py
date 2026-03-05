"""
AkShare 金融数据获取工具
用于获取央行利率决议、LPR、宏观经济数据等
"""
import akshare as ak
import pandas as pd
import sys
from typing import Optional


class FinancialDataFetcher:
    """金融数据获取器"""

    def __init__(self):
        """初始化"""
        pd.set_option('display.max_columns', None)  # 显示所有列
        pd.set_option('display.width', 1000)  # 设置显示宽度

    def get_china_central_bank_rates(self) -> Optional[pd.DataFrame]:
        """
        获取中国央行利率决议数据

        Returns:
            DataFrame: 包含日期、今值、前值等信息
        """
        try:
            print("=" * 50)
            print("获取中国央行利率决议数据")
            print("=" * 50)
            df = ak.macro_bank_china_interest_rate()
            print(f"数据行数: {len(df)}")
            print("\n最近5次利率决议:")
            print(df.tail())
            return df
        except Exception as e:
            print(f"获取中国央行利率数据失败: {e}")
            return None

    def get_usa_fed_rates(self) -> Optional[pd.DataFrame]:
        """
        获取美联储利率决议数据

        Returns:
            DataFrame: 包含日期、今值、前值等信息
        """
        try:
            print("\n" + "=" * 50)
            print("获取美联储利率决议数据")
            print("=" * 50)
            df = ak.macro_bank_usa_interest_rate()
            print(f"数据行数: {len(df)}")
            print("\n最近5次利率决议:")
            print(df.tail())
            return df
        except Exception as e:
            print(f"获取美联储利率数据失败: {e}")
            return None

    def get_china_lpr(self) -> Optional[pd.DataFrame]:
        """
        获取中国LPR（贷款市场报价利率）数据

        Returns:
            DataFrame: LPR历史数据
        """
        try:
            print("\n" + "=" * 50)
            print("获取中国LPR数据")
            print("=" * 50)
            df = ak.macro_china_lpr()
            print(f"数据行数: {len(df)}")
            print("\n最近10条LPR数据:")
            print(df.tail(10))
            return df
        except Exception as e:
            print(f"获取LPR数据失败: {e}")
            return None

    def get_china_macro_data(self) -> Optional[pd.DataFrame]:
        """
        获取中国宏观经济数据（GDP、CPI等）

        Returns:
            DataFrame: 宏观经济指标数据
        """
        try:
            print("\n" + "=" * 50)
            print("获取中国宏观经济数据（GDP季度数据）")
            print("=" * 50)
            # 使用正确的接口获取GDP数据
            df = ak.macro_china_gdp()
            print(f"数据行数: {len(df)}")
            print("\n宏观数据概览:")
            print(df.tail(20))
            return df
        except Exception as e:
            print(f"获取宏观数据失败: {e}")
            return None

    def get_shibor_rate(self) -> Optional[pd.DataFrame]:
        """
        获取上海银行间同业拆放利率（Shibor）

        Returns:
            DataFrame: Shibor利率数据
        """
        try:
            print("\n" + "=" * 50)
            print("获取Shibor利率数据")
            print("=" * 50)
            # 使用正确的接口获取Shibor数据
            df = ak.rate_interbank(market="人民币", symbol="隔夜")
            print(f"数据行数: {len(df)}")
            print("\n最近10条Shibor数据:")
            print(df.tail(10))
            return df
        except Exception as e:
            print(f"获取Shibor数据失败: {e}")
            return None

    def fetch_all_data(self):
        """获取所有金融数据"""
        print("\n" + "🚀" * 25)
        print("开始获取金融数据")
        print("🚀" * 25 + "\n")

        # 获取各类数据
        china_rates = self.get_china_central_bank_rates()
        usa_rates = self.get_usa_fed_rates()
        lpr_data = self.get_china_lpr()
        macro_data = self.get_china_macro_data()
        shibor_data = self.get_shibor_rate()

        print("\n" + "=" * 50)
        print("✅ 数据获取完成")
        print("=" * 50)

        return {
            "china_rates": china_rates,
            "usa_rates": usa_rates,
            "lpr_data": lpr_data,
            "macro_data": macro_data,
            "shibor_data": shibor_data,
        }


def main():
    """主函数"""
    import argparse

    # 解析命令行参数
    parser = argparse.ArgumentParser(description='AkShare 金融数据获取工具')
    parser.add_argument('--save', '-s', action='store_true', help='保存数据为CSV文件')
    parser.add_argument('--no-save', action='store_true', help='不保存数据（默认行为）')
    args = parser.parse_args()

    # 创建数据获取器
    fetcher = FinancialDataFetcher()

    # 获取所有数据
    all_data = fetcher.fetch_all_data()

    # 判断是否保存数据
    should_save = args.save

    # 如果没有指定 --save 或 --no-save，则询问用户
    if not args.save and not args.no_save:
        try:
            save_to_csv = input("\n是否将数据保存为CSV文件？(y/n): ").strip().lower()
            should_save = (save_to_csv == 'y')
        except (EOFError, KeyboardInterrupt):
            print("\n跳过保存步骤")
            should_save = False

    if should_save:
        print("\n正在保存数据...")
        for name, df in all_data.items():
            if df is not None:
                filename = f"{name}.csv"
                df.to_csv(filename, index=False, encoding='utf-8-sig')
                print(f"已保存: {filename}")
        print("所有数据已保存完成！")


if __name__ == "__main__":
    main()
