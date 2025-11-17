# 天气查询功能

## 功能说明

本模块提供了查询当前天气信息的功能，支持查询全球任意城市的实时天气数据。

## 特性

- ✅ 查询实时天气信息
- ✅ 支持中文城市名称
- ✅ 提供详细天气数据（温度、湿度、风速、气压等）
- ✅ 支持简化天气信息查询
- ✅ 免费API，无需注册
- ✅ 异常处理和错误提示

## 安装依赖

```bash
pip install requests
```

## 使用方法

### 方法1：直接运行示例

```bash
python weather.py
```

### 方法2：在代码中使用

```python
from weather import WeatherQuery

# 创建天气查询实例
weather = WeatherQuery()

# 查询并打印天气信息
weather.print_weather("北京")

# 获取详细天气数据字典
data = weather.get_current_weather("上海")
print(data)

# 获取简化天气信息
simple = weather.get_simple_weather("广州")
print(simple)
```

### 方法3：交互式查询

```python
from weather import WeatherQuery

weather = WeatherQuery()
city = input("请输入城市名称: ")
weather.print_weather(city)
```

## API 返回数据说明

`get_current_weather()` 方法返回包含以下字段的字典：

- `city`: 查询的城市名称
- `location_name`: 地理位置名称
- `country`: 国家
- `temperature`: 当前温度（摄氏度）
- `feels_like`: 体感温度（摄氏度）
- `weather_desc`: 天气描述（如：晴、多云、雨等）
- `humidity`: 湿度（%）
- `wind_speed`: 风速（km/h）
- `wind_dir`: 风向
- `pressure`: 气压（mb）
- `visibility`: 能见度（km）
- `uv_index`: 紫外线指数
- `query_time`: 查询时间

## 示例输出

```
==================================================
📍 Beijing, China
==================================================
🌡️  温度: 15°C (体感 13°C)
☁️  天气: 晴
💧 湿度: 45%
💨 风速: 12 km/h (N)
🔆 气压: 1015 mb
👁️  能见度: 10 km
☀️  紫外线指数: 5
🕐 查询时间: 2025-11-17 10:30:00
==================================================
```

## 支持的城市

- 支持中文城市名称：北京、上海、广州、深圳等
- 支持英文城市名称：Beijing, Shanghai, New York, London等
- 支持全球主要城市查询

## 技术说明

- 使用 [wttr.in](https://wttr.in) 提供的免费天气API
- 支持JSON和纯文本两种格式
- 默认使用中文语言显示
- 超时设置为10秒，确保请求不会长时间挂起

## 错误处理

程序包含完善的错误处理机制：
- 网络请求失败时返回错误信息
- 数据解析失败时提供友好提示
- 超时保护避免程序卡死

## 许可

本模块使用的天气数据来自 wttr.in 服务，遵循其使用条款。
