<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">统计图表</h2>
      <p class="text-gray-600">绘制直方图、箱线图、散点图等统计图表</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 控制面板 -->
      <div class="lg:col-span-1 space-y-4">
        <!-- 数据输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">数据输入</label>
          <textarea
            v-model="dataInput"
            rows="6"
            placeholder="输入数据，用逗号、空格或换行分隔&#10;例如: 1, 2, 3, 4, 5&#10;或者: 1 2 3 4 5&#10;或者每行一个数字"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 resize-none text-sm"
          ></textarea>
          <div class="mt-2 flex justify-between items-center">
            <span class="text-xs text-gray-500">数据点数: {{ parsedData.length }}</span>
            <button
              @click="generateSampleData"
              class="text-xs bg-gray-200 hover:bg-gray-300 px-2 py-1 rounded transition-colors"
            >
              生成示例数据
            </button>
          </div>
        </div>

        <!-- 图表类型选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">图表类型</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input
                v-model="chartType"
                type="radio"
                value="histogram"
                class="mr-2"
              />
              <span class="text-sm">直方图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="chartType"
                type="radio"
                value="boxplot"
                class="mr-2"
              />
              <span class="text-sm">箱线图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="chartType"
                type="radio"
                value="scatter"
                class="mr-2"
              />
              <span class="text-sm">散点图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="chartType"
                type="radio"
                value="line"
                class="mr-2"
              />
              <span class="text-sm">折线图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="chartType"
                type="radio"
                value="bar"
                class="mr-2"
              />
              <span class="text-sm">柱状图</span>
            </label>
          </div>
        </div>

        <!-- 图表参数 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">图表参数</label>
          
          <!-- 直方图参数 -->
          <div v-if="chartType === 'histogram'" class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">分组数量</label>
              <input
                v-model.number="histogramBins"
                type="number"
                min="5"
                max="50"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>

          <!-- 散点图参数 -->
          <div v-if="chartType === 'scatter'" class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">Y轴数据 (可选)</label>
              <textarea
                v-model="yDataInput"
                rows="3"
                placeholder="如果不输入，将使用索引作为X轴"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500 resize-none"
              ></textarea>
            </div>
          </div>
        </div>

        <!-- 绘图按钮 -->
        <button
          @click="generateChart"
          :disabled="parsedData.length === 0 || loading"
          class="w-full bg-primary-600 text-white py-2 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '生成中...' : '生成图表' }}
        </button>

        <!-- 统计信息 -->
        <div v-if="parsedData.length > 0" class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">统计信息</h3>
          <div class="space-y-1 text-xs">
            <div class="flex justify-between">
              <span>样本大小:</span>
              <span class="font-mono">{{ statistics.count }}</span>
            </div>
            <div class="flex justify-between">
              <span>均值:</span>
              <span class="font-mono">{{ statistics.mean }}</span>
            </div>
            <div class="flex justify-between">
              <span>中位数:</span>
              <span class="font-mono">{{ statistics.median }}</span>
            </div>
            <div class="flex justify-between">
              <span>标准差:</span>
              <span class="font-mono">{{ statistics.std }}</span>
            </div>
            <div class="flex justify-between">
              <span>最小值:</span>
              <span class="font-mono">{{ statistics.min }}</span>
            </div>
            <div class="flex justify-between">
              <span>最大值:</span>
              <span class="font-mono">{{ statistics.max }}</span>
            </div>
          </div>
        </div>

        <!-- 示例数据 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">示例数据</h3>
          <div class="space-y-1">
            <button
              v-for="example in dataExamples"
              :key="example.name"
              @click="loadExample(example)"
              class="block w-full text-left text-xs bg-white p-2 rounded border hover:bg-gray-50 transition-colors"
            >
              <div class="font-medium text-primary-600">{{ example.name }}</div>
              <div class="text-gray-600">{{ example.description }}</div>
            </button>
          </div>
        </div>
      </div>

      <!-- 图表显示区域 -->
      <div class="lg:col-span-2">
        <div class="bg-white rounded-lg shadow-sm border p-4">
          <div class="flex justify-between items-center mb-4">
            <h3 class="text-lg font-semibold text-gray-900">{{ getChartTitle() }}</h3>
            <div class="space-x-2">
              <button
                @click="exportChart"
                class="text-xs bg-green-500 text-white px-3 py-1 rounded hover:bg-green-600 transition-colors"
              >
                导出图表
              </button>
            </div>
          </div>
          
          <!-- SVG 图表区域 -->
          <div class="chart-container bg-gray-50 border rounded" style="height: 500px;">
            <svg
              ref="chartSvg"
              width="100%"
              height="100%"
              viewBox="0 0 600 400"
              class="w-full h-full bg-white"
            >
              <!-- 图表内容将通过JavaScript动态生成 -->
              <g v-if="chartData">
                <!-- 坐标轴 -->
                <g class="axes">
                  <!-- X轴 -->
                  <line x1="60" y1="340" x2="540" y2="340" stroke="#374151" stroke-width="1"/>
                  <!-- Y轴 -->
                  <line x1="60" y1="340" x2="60" y2="60" stroke="#374151" stroke-width="1"/>
                </g>

                <!-- 网格线 -->
                <g class="grid" stroke="#e5e7eb" stroke-width="0.5">
                  <g v-for="i in 8" :key="'grid-x-' + i">
                    <line :x1="60 + i * 60" y1="340" :x2="60 + i * 60" y2="60"/>
                  </g>
                  <g v-for="i in 7" :key="'grid-y-' + i">
                    <line x1="60" :y1="340 - i * 40" x2="540" :y2="340 - i * 40"/>
                  </g>
                </g>

                <!-- 直方图 -->
                <g v-if="chartType === 'histogram' && chartData.bars">
                  <rect
                    v-for="(bar, index) in chartData.bars"
                    :key="index"
                    :x="bar.x"
                    :y="bar.y"
                    :width="bar.width"
                    :height="bar.height"
                    fill="#3b82f6"
                    fill-opacity="0.7"
                    stroke="#1d4ed8"
                    stroke-width="1"
                  />
                </g>

                <!-- 箱线图 -->
                <g v-if="chartType === 'boxplot' && chartData.boxplot">
                  <!-- 箱体 -->
                  <rect
                    :x="chartData.boxplot.box.x"
                    :y="chartData.boxplot.box.y"
                    :width="chartData.boxplot.box.width"
                    :height="chartData.boxplot.box.height"
                    fill="#3b82f6"
                    fill-opacity="0.3"
                    stroke="#1d4ed8"
                    stroke-width="2"
                  />
                  <!-- 中位数线 -->
                  <line
                    :x1="chartData.boxplot.median.x1"
                    :y1="chartData.boxplot.median.y1"
                    :x2="chartData.boxplot.median.x2"
                    :y2="chartData.boxplot.median.y2"
                    stroke="#1d4ed8"
                    stroke-width="3"
                  />
                  <!-- 须线 -->
                  <line
                    :x1="chartData.boxplot.whisker1.x1"
                    :y1="chartData.boxplot.whisker1.y1"
                    :x2="chartData.boxplot.whisker1.x2"
                    :y2="chartData.boxplot.whisker1.y2"
                    stroke="#1d4ed8"
                    stroke-width="2"
                  />
                  <line
                    :x1="chartData.boxplot.whisker2.x1"
                    :y1="chartData.boxplot.whisker2.y1"
                    :x2="chartData.boxplot.whisker2.x2"
                    :y2="chartData.boxplot.whisker2.y2"
                    stroke="#1d4ed8"
                    stroke-width="2"
                  />
                </g>

                <!-- 散点图 -->
                <g v-if="chartType === 'scatter' && chartData.points">
                  <circle
                    v-for="(point, index) in chartData.points"
                    :key="index"
                    :cx="point.x"
                    :cy="point.y"
                    r="3"
                    fill="#3b82f6"
                    fill-opacity="0.7"
                  />
                </g>

                <!-- 折线图 -->
                <g v-if="chartType === 'line' && chartData.path">
                  <path
                    :d="chartData.path"
                    fill="none"
                    stroke="#3b82f6"
                    stroke-width="2"
                  />
                  <g v-if="chartData.points">
                    <circle
                      v-for="(point, index) in chartData.points"
                      :key="index"
                      :cx="point.x"
                      :cy="point.y"
                      r="2"
                      fill="#3b82f6"
                    />
                  </g>
                </g>

                <!-- 柱状图 -->
                <g v-if="chartType === 'bar' && chartData.bars">
                  <rect
                    v-for="(bar, index) in chartData.bars"
                    :key="index"
                    :x="bar.x"
                    :y="bar.y"
                    :width="bar.width"
                    :height="bar.height"
                    fill="#3b82f6"
                    fill-opacity="0.7"
                    stroke="#1d4ed8"
                    stroke-width="1"
                  />
                </g>

                <!-- 坐标轴标签 -->
                <g class="labels text-xs fill-gray-600">
                  <text x="300" y="390" text-anchor="middle">{{ getXAxisLabel() }}</text>
                  <text x="20" y="200" text-anchor="middle" transform="rotate(-90, 20, 200)">{{ getYAxisLabel() }}</text>
                </g>
              </g>

              <!-- 空状态 -->
              <text v-if="!chartData" x="300" y="200" text-anchor="middle" class="text-sm fill-gray-500">
                输入数据并选择图表类型，然后点击生成图表
              </text>
            </svg>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'StatisticsPlot',
  setup() {
    const dataInput = ref('')
    const yDataInput = ref('')
    const chartType = ref('histogram')
    const histogramBins = ref(10)
    const loading = ref(false)
    const chartData = ref(null)
    const chartSvg = ref(null)

    const dataExamples = [
      {
        name: '正态分布数据',
        description: '模拟正态分布的随机数据',
        data: generateNormalData(100, 50, 15)
      },
      {
        name: '考试成绩',
        description: '学生考试成绩分布',
        data: [85, 92, 78, 96, 88, 73, 91, 84, 79, 95, 87, 82, 90, 76, 89, 93, 81, 86, 94, 77]
      },
      {
        name: '销售数据',
        description: '月度销售额数据',
        data: [120, 135, 148, 162, 158, 171, 185, 192, 178, 165, 156, 143]
      },
      {
        name: '温度数据',
        description: '一周内的温度变化',
        data: [22, 24, 26, 28, 25, 23, 21, 19, 20, 22, 25, 27, 29, 26]
      }
    ]

    // 解析输入数据
    const parsedData = computed(() => {
      if (!dataInput.value.trim()) return []
      
      try {
        const numbers = dataInput.value
          .split(/[,\s\n]+/)
          .map(str => str.trim())
          .filter(str => str !== '')
          .map(str => parseFloat(str))
          .filter(num => !isNaN(num))
        
        return numbers
      } catch {
        return []
      }
    })

    // 解析Y轴数据（散点图用）
    const parsedYData = computed(() => {
      if (!yDataInput.value.trim()) return []
      
      try {
        const numbers = yDataInput.value
          .split(/[,\s\n]+/)
          .map(str => str.trim())
          .filter(str => str !== '')
          .map(str => parseFloat(str))
          .filter(num => !isNaN(num))
        
        return numbers
      } catch {
        return []
      }
    })

    // 统计信息
    const statistics = computed(() => {
      if (parsedData.value.length === 0) {
        return { count: 0, mean: 0, median: 0, std: 0, min: 0, max: 0 }
      }
      
      const data = parsedData.value
      const sorted = [...data].sort((a, b) => a - b)
      const count = data.length
      const mean = data.reduce((sum, val) => sum + val, 0) / count
      const variance = data.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / count
      const std = Math.sqrt(variance)
      const median = count % 2 === 0 ? 
        (sorted[count/2 - 1] + sorted[count/2]) / 2 : 
        sorted[Math.floor(count/2)]
      
      return {
        count,
        mean: mean.toFixed(2),
        median: median.toFixed(2),
        std: std.toFixed(2),
        min: Math.min(...data).toFixed(2),
        max: Math.max(...data).toFixed(2)
      }
    })

    function generateNormalData(n, mean, std) {
      const data = []
      for (let i = 0; i < n; i++) {
        // Box-Muller变换生成正态分布
        const u1 = Math.random()
        const u2 = Math.random()
        const z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2)
        data.push(mean + std * z)
      }
      return data.map(x => Math.round(x * 100) / 100)
    }

    const generateChart = () => {
      if (parsedData.value.length === 0) return

      loading.value = true
      
      try {
        switch (chartType.value) {
          case 'histogram':
            chartData.value = generateHistogram()
            break
          case 'boxplot':
            chartData.value = generateBoxplot()
            break
          case 'scatter':
            chartData.value = generateScatter()
            break
          case 'line':
            chartData.value = generateLine()
            break
          case 'bar':
            chartData.value = generateBar()
            break
        }
      } finally {
        loading.value = false
      }
    }

    const generateHistogram = () => {
      const data = parsedData.value
      const min = Math.min(...data)
      const max = Math.max(...data)
      const binWidth = (max - min) / histogramBins.value
      
      const bins = new Array(histogramBins.value).fill(0)
      
      data.forEach(value => {
        const binIndex = Math.min(Math.floor((value - min) / binWidth), histogramBins.value - 1)
        bins[binIndex]++
      })
      
      const maxCount = Math.max(...bins)
      const barWidth = 480 / histogramBins.value
      
      const bars = bins.map((count, index) => ({
        x: 60 + index * barWidth,
        y: 340 - (count / maxCount) * 280,
        width: barWidth - 2,
        height: (count / maxCount) * 280
      }))
      
      return { bars }
    }

    const generateBoxplot = () => {
      const data = [...parsedData.value].sort((a, b) => a - b)
      const n = data.length
      
      const q1 = data[Math.floor(n * 0.25)]
      const median = n % 2 === 0 ? (data[n/2 - 1] + data[n/2]) / 2 : data[Math.floor(n/2)]
      const q3 = data[Math.floor(n * 0.75)]
      const min = data[0]
      const max = data[n - 1]
      
      const dataRange = max - min
      const scale = 280 / dataRange
      
      const boxplot = {
        box: {
          x: 200,
          y: 340 - (q3 - min) * scale,
          width: 200,
          height: (q3 - q1) * scale
        },
        median: {
          x1: 200,
          y1: 340 - (median - min) * scale,
          x2: 400,
          y2: 340 - (median - min) * scale
        },
        whisker1: {
          x1: 300,
          y1: 340 - (max - min) * scale,
          x2: 300,
          y2: 340 - (q3 - min) * scale
        },
        whisker2: {
          x1: 300,
          y1: 340 - (q1 - min) * scale,
          x2: 300,
          y2: 340 - (min - min) * scale
        }
      }
      
      return { boxplot }
    }

    const generateScatter = () => {
      const xData = parsedData.value
      const yData = parsedYData.value.length > 0 ? parsedYData.value : xData.map((_, i) => i)
      
      const minLength = Math.min(xData.length, yData.length)
      const xMin = Math.min(...xData.slice(0, minLength))
      const xMax = Math.max(...xData.slice(0, minLength))
      const yMin = Math.min(...yData.slice(0, minLength))
      const yMax = Math.max(...yData.slice(0, minLength))
      
      const xRange = xMax - xMin || 1
      const yRange = yMax - yMin || 1
      
      const points = []
      for (let i = 0; i < minLength; i++) {
        points.push({
          x: 60 + ((xData[i] - xMin) / xRange) * 480,
          y: 340 - ((yData[i] - yMin) / yRange) * 280
        })
      }
      
      return { points }
    }

    const generateLine = () => {
      const data = parsedData.value
      const min = Math.min(...data)
      const max = Math.max(...data)
      const range = max - min || 1
      
      const points = data.map((value, index) => ({
        x: 60 + (index / (data.length - 1)) * 480,
        y: 340 - ((value - min) / range) * 280
      }))
      
      let path = `M ${points[0].x} ${points[0].y}`
      for (let i = 1; i < points.length; i++) {
        path += ` L ${points[i].x} ${points[i].y}`
      }
      
      return { points, path }
    }

    const generateBar = () => {
      const data = parsedData.value
      const max = Math.max(...data)
      const barWidth = 480 / data.length
      
      const bars = data.map((value, index) => ({
        x: 60 + index * barWidth + 2,
        y: 340 - (value / max) * 280,
        width: barWidth - 4,
        height: (value / max) * 280
      }))
      
      return { bars }
    }

    const getChartTitle = () => {
      const titles = {
        histogram: '直方图',
        boxplot: '箱线图',
        scatter: '散点图',
        line: '折线图',
        bar: '柱状图'
      }
      return titles[chartType.value] || '统计图表'
    }

    const getXAxisLabel = () => {
      if (chartType.value === 'scatter' && parsedYData.value.length > 0) {
        return 'X 值'
      }
      return chartType.value === 'line' || chartType.value === 'bar' ? '索引' : '数值'
    }

    const getYAxisLabel = () => {
      if (chartType.value === 'histogram') return '频数'
      if (chartType.value === 'scatter' && parsedYData.value.length > 0) return 'Y 值'
      return '数值'
    }

    const generateSampleData = () => {
      const sampleData = generateNormalData(50, 100, 15)
      dataInput.value = sampleData.join(', ')
    }

    const loadExample = (example) => {
      dataInput.value = example.data.join(', ')
    }

    const exportChart = () => {
      if (!chartSvg.value) return
      
      const svgData = new XMLSerializer().serializeToString(chartSvg.value)
      const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' })
      const svgUrl = URL.createObjectURL(svgBlob)
      
      const downloadLink = document.createElement('a')
      downloadLink.href = svgUrl
      downloadLink.download = `statistics-chart-${Date.now()}.svg`
      document.body.appendChild(downloadLink)
      downloadLink.click()
      document.body.removeChild(downloadLink)
      URL.revokeObjectURL(svgUrl)
    }

    return {
      dataInput,
      yDataInput,
      chartType,
      histogramBins,
      loading,
      chartData,
      chartSvg,
      dataExamples,
      parsedData,
      parsedYData,
      statistics,
      generateChart,
      getChartTitle,
      getXAxisLabel,
      getYAxisLabel,
      generateSampleData,
      loadExample,
      exportChart
    }
  }
}
</script>

<style scoped>
.chart-container {
  position: relative;
  overflow: hidden;
}
</style>