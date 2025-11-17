# -*- coding: utf-8 -*-
"""
天气查询模块
提供查询当前天气信息的功能
"""

import requests
from datetime import datetime


class WeatherQuery:
    """天气查询类"""
    
    def __init__(self, api_key=None):
        """
        初始化天气查询
        
        Args:
            api_key: API密钥（可选，使用免费的wttr.in服务时不需要）
        """
        self.api_key = api_key
        self.base_url = "https://wttr.in"
    
    def get_current_weather(self, city="北京", lang="zh-cn"):
        """
        查询指定城市的当前天气
        
        Args:
            city: 城市名称，默认为"北京"
            lang: 语言设置，默认为"zh-cn"（简体中文）
        
        Returns:
            dict: 包含天气信息的字典
        """
        try:
            # 使用wttr.in的JSON格式API
            url = f"{self.base_url}/{city}?format=j1&lang={lang}"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # 解析天气数据
            current = data['current_condition'][0]
            location = data['nearest_area'][0]
            
            weather_info = {
                'city': city,
                'location_name': location.get('areaName', [{}])[0].get('value', city),
                'country': location.get('country', [{}])[0].get('value', ''),
                'temperature': current.get('temp_C', 'N/A'),
                'feels_like': current.get('FeelsLikeC', 'N/A'),
                'weather_desc': current.get('lang_zh-cn', [{}])[0].get('value', 
                                current.get('weatherDesc', [{}])[0].get('value', 'N/A')),
                'humidity': current.get('humidity', 'N/A'),
                'wind_speed': current.get('windspeedKmph', 'N/A'),
                'wind_dir': current.get('winddir16Point', 'N/A'),
                'pressure': current.get('pressure', 'N/A'),
                'visibility': current.get('visibility', 'N/A'),
                'uv_index': current.get('uvIndex', 'N/A'),
                'query_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return weather_info
            
        except requests.exceptions.RequestException as e:
            return {
                'error': f'网络请求失败: {str(e)}',
                'query_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except (KeyError, IndexError) as e:
            return {
                'error': f'数据解析失败: {str(e)}',
                'query_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
    
    def get_simple_weather(self, city="北京"):
        """
        获取简化的天气信息（纯文本格式）
        
        Args:
            city: 城市名称，默认为"北京"
        
        Returns:
            str: 格式化的天气信息字符串
        """
        try:
            url = f"{self.base_url}/{city}?lang=zh-cn&format=3"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            return response.text.strip()
            
        except requests.exceptions.RequestException as e:
            return f"查询失败: {str(e)}"
    
    def print_weather(self, city="北京"):
        """
        打印格式化的天气信息
        
        Args:
            city: 城市名称，默认为"北京"
        """
        weather = self.get_current_weather(city)
        
        if 'error' in weather:
            print(f"❌ 错误: {weather['error']}")
            return
        
        print(f"\n{'='*50}")
        print(f"📍 {weather['location_name']}, {weather['country']}")
        print(f"{'='*50}")
        print(f"🌡️  温度: {weather['temperature']}°C (体感 {weather['feels_like']}°C)")
        print(f"☁️  天气: {weather['weather_desc']}")
        print(f"💧 湿度: {weather['humidity']}%")
        print(f"💨 风速: {weather['wind_speed']} km/h ({weather['wind_dir']})")
        print(f"🔆 气压: {weather['pressure']} mb")
        print(f"👁️  能见度: {weather['visibility']} km")
        print(f"☀️  紫外线指数: {weather['uv_index']}")
        print(f"🕐 查询时间: {weather['query_time']}")
        print(f"{'='*50}\n")


def main():
    """主函数 - 示例用法"""
    weather_query = WeatherQuery()
    
    # 示例1: 查询北京天气
    print("示例1: 查询北京天气")
    weather_query.print_weather("北京")
    
    # 示例2: 获取详细天气数据
    print("\n示例2: 获取上海详细天气数据")
    shanghai_weather = weather_query.get_current_weather("上海")
    print(shanghai_weather)
    
    # 示例3: 获取简化天气信息
    print("\n示例3: 获取广州简化天气信息")
    guangzhou_simple = weather_query.get_simple_weather("广州")
    print(guangzhou_simple)


if __name__ == "__main__":
    main()
