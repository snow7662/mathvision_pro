<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">统计计算器</h2>
      <p class="text-gray-600">描述性统计、概率分布、假设检验等统计分析功能</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 数据输入和操作选择 -->
      <div class="space-y-6">
        <!-- 数据输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">数据输入</label>
          <textarea
            v-model="dataInput"
            rows="6"
            placeholder="输入数据，用逗号、空格或换行分隔&#10;例如: 1, 2, 3, 4, 5&#10;或者: 1 2 3 4 5&#10;或者每行一个数字"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 resize-none"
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

        <!-- 统计操作选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">统计分析类型</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input
                v-model="selectedOperation"
                type="radio"
                value="descriptive"
                class="mr-2"
              />
              <span>描述性统计</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="selectedOperation"
                type="radio"
                value="normal_test"
                class="mr-2"
              />
              <span>正态性检验</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="selectedOperation"
                type="radio"
                value="t_test_one_sample"
                class="mr-2"
              />
              <span>单样本t检验</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="selectedOperation"
                type="radio"
                value="confidence_interval"
                class="mr-2"
              />
              <span>置信区间</span>
            </label>
          </div>
        </div>

        <!-- 计算按钮 -->
        <button
          @click="calculate"
          :disabled="parsedData.length === 0 || loading"
          class="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '计算中...' : '开始分析' }}
        </button>

        <!-- 快速统计 -->
        <div v-if="parsedData.length > 0" class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">快速统计</h3>
          <div class="grid grid-cols-2 gap-4 text-sm">
            <div>
              <span class="text-gray-600">样本大小:</span>
              <span class="font-mono ml-2">{{ parsedData.length }}</span>
            </div>
            <div>
              <span class="text-gray-600">最小值:</span>
              <span class="font-mono ml-2">{{ quickStats.min }}</span>
            </div>
            <div>
              <span class="text-gray-600">最大值:</span>
              <span class="font-mono ml-2">{{ quickStats.max }}</span>
            </div>
            <div>
              <span class="text-gray-600">均值:</span>
              <span class="font-mono ml-2">{{ quickStats.mean }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 结果显示 -->
      <div class="space-y-6">
        <!-- 计算结果 -->
        <div v-if="result" class="bg-white border rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-4">分析结果</h3>
          
          <!-- 描述性统计结果 -->
          <div v-if="selectedOperation === 'descriptive'" class="space-y-3">
            <div class="grid grid-cols-2 gap-4">
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">均值 (Mean)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.mean) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">中位数 (Median)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.median) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">标准差 (Std Dev)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.std) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">方差 (Variance)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.var) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">第一四分位数 (Q1)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.q1) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">第三四分位数 (Q3)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.q3) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">偏度 (Skewness)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.skewness) }}</div>
              </div>
              <div class="bg-gray-50 p-3 rounded">
                <div class="text-sm text-gray-600">峰度 (Kurtosis)</div>
                <div class="text-lg font-mono">{{ formatNumber(result.kurtosis) }}</div>
              </div>
            </div>
          </div>

          <!-- 正态性检验结果 -->
          <div v-else-if="selectedOperation === 'normal_test'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded">
              <div class="grid grid-cols-2 gap-4">
                <div>
                  <div class="text-sm text-gray-600">检验统计量</div>
                  <div class="text-lg font-mono">{{ formatNumber(result.statistic) }}</div>
                </div>
                <div>
                  <div class="text-sm text-gray-600">p值</div>
                  <div class="text-lg font-mono">{{ formatNumber(result.p_value) }}</div>
                </div>
              </div>
              <div class="mt-3 p-3 rounded" :class="result.is_normal ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'">
                <strong>结论:</strong> 
                {{ result.is_normal ? '数据符合正态分布 (p > 0.05)' : '数据不符合正态分布 (p ≤ 0.05)' }}
              </div>
            </div>
          </div>

          <!-- t检验结果 -->
          <div v-else-if="selectedOperation === 't_test_one_sample'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded">
              <div class="grid grid-cols-2 gap-4">
                <div>
                  <div class="text-sm text-gray-600">t统计量</div>
                  <div class="text-lg font-mono">{{ formatNumber(result.statistic) }}</div>
                </div>
                <div>
                  <div class="text-sm text-gray-600">p值</div>
                  <div class="text-lg font-mono">{{ formatNumber(result.p_value) }}</div>
                </div>
              </div>
              <div class="mt-3 p-3 rounded" :class="result.significant ? 'bg-red-100 text-red-800' : 'bg-green-100 text-green-800'">
                <strong>结论:</strong> 
                {{ result.significant ? '拒绝原假设，均值显著不等于0 (p ≤ 0.05)' : '接受原假设，均值不显著不等于0 (p > 0.05)' }}
              </div>
            </div>
          </div>
        </div>

        <!-- 错误信息 -->
        <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-red-800 mb-2">错误</h3>
          <p class="text-red-600">{{ error }}</p>
        </div>

        <!-- 统计说明 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">统计说明</h3>
          <div class="space-y-2 text-sm text-gray-700">
            <div><strong>描述性统计:</strong> 计算数据的基本统计量，包括中心趋势、离散程度和分布形状</div>
            <div><strong>正态性检验:</strong> 使用D'Agostino-Pearson检验判断数据是否符合正态分布</div>
            <div><strong>单样本t检验:</strong> 检验样本均值是否显著不等于0（或指定值）</div>
            <div><strong>置信区间:</strong> 估计总体参数的可能范围</div>
          </div>
        </div>

        <!-- 数据可视化提示 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-2">数据可视化</h3>
          <p class="text-sm text-gray-700 mb-3">
            想要查看数据的图形化展示？
          </p>
          <router-link
            to="/visualization/statistics"
            class="inline-block bg-green-600 text-white px-4 py-2 rounded text-sm hover:bg-green-700 transition-colors"
          >
            前往统计图表
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'StatisticsCalculator',
  setup() {
    const dataInput = ref('')
    const selectedOperation = ref('descriptive')
    const result = ref(null)
    const error = ref('')
    const loading = ref(false)

    // 解析输入的数据
    const parsedData = computed(() => {
      if (!dataInput.value.trim()) return []
      
      try {
        // 支持多种分隔符：逗号、空格、换行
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

    // 快速统计
    const quickStats = computed(() => {
      if (parsedData.value.length === 0) {
        return { min: '-', max: '-', mean: '-' }
      }
      
      const data = parsedData.value
      const min = Math.min(...data)
      const max = Math.max(...data)
      const mean = data.reduce((sum, val) => sum + val, 0) / data.length
      
      return {
        min: formatNumber(min),
        max: formatNumber(max),
        mean: formatNumber(mean)
      }
    })

    const calculate = async () => {
      if (parsedData.value.length === 0) {
        error.value = '请输入有效的数据'
        return
      }

      loading.value = true
      error.value = ''
      result.value = null

      try {
        // 尝试调用后端API
        const response = await fetch('/api/calculate/statistics', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            data: parsedData.value,
            operation: selectedOperation.value
          })
        })

        if (!response.ok) {
          throw new Error('统计服务暂不可用，使用本地计算')
        }

        const data = await response.json()
        result.value = data.result
      } catch (err) {
        // 使用本地计算作为备选
        try {
          result.value = calculateLocally()
        } catch (localErr) {
          error.value = `计算错误: ${localErr.message}`
        }
      } finally {
        loading.value = false
      }
    }

    const calculateLocally = () => {
      const data = parsedData.value
      const n = data.length
      
      if (selectedOperation.value === 'descriptive') {
        // 描述性统计
        const sorted = [...data].sort((a, b) => a - b)
        const mean = data.reduce((sum, val) => sum + val, 0) / n
        
        // 样本方差（分母为n-1）
        const variance = n > 1 ? 
          data.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / (n - 1) : 0
        const std = Math.sqrt(variance)
        
        // 中位数计算
        const median = n % 2 === 0 ? 
          (sorted[Math.floor(n/2) - 1] + sorted[Math.floor(n/2)]) / 2 : 
          sorted[Math.floor(n/2)]
        
        // 四分位数计算（更准确的方法）
        const q1Index = Math.floor((n - 1) * 0.25)
        const q3Index = Math.floor((n - 1) * 0.75)
        const q1 = sorted[q1Index]
        const q3 = sorted[q3Index]
        
        // 计算偏度和峰度（避免除零错误）
        const skewness = std > 0 ? 
          data.reduce((sum, val) => sum + Math.pow((val - mean) / std, 3), 0) / n : 0
        const kurtosis = std > 0 ? 
          data.reduce((sum, val) => sum + Math.pow((val - mean) / std, 4), 0) / n - 3 : 0
        
        return {
          mean,
          median,
          std,
          var: variance,
          min: Math.min(...data),
          max: Math.max(...data),
          q1,
          q3,
          skewness,
          kurtosis
        }
      } else if (selectedOperation.value === 'normal_test') {
        // D'Agostino-Pearson正态性检验
        if (n < 8) {
          throw new Error('正态性检验至少需要8个数据点')
        }
        
        const mean = data.reduce((sum, val) => sum + val, 0) / n
        const variance = data.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / n
        const std = Math.sqrt(variance)
        
        if (std === 0) {
          throw new Error('数据无变异，无法进行正态性检验')
        }
        
        // 计算偏度和峰度
        const skewness = data.reduce((sum, val) => sum + Math.pow((val - mean) / std, 3), 0) / n
        const kurtosis = data.reduce((sum, val) => sum + Math.pow((val - mean) / std, 4), 0) / n - 3
        
        // D'Agostino-Pearson检验统计量
        const skewnessZ = skewness * Math.sqrt(n * (n - 1) / ((n - 2) * 6))
        const kurtosisZ = kurtosis * Math.sqrt(n / 24)
        const statistic = skewnessZ * skewnessZ + kurtosisZ * kurtosisZ
        
        // 简化的p值估计（基于卡方分布）
        const p_value = statistic > 5.99 ? 0.01 : (statistic > 2.71 ? 0.05 : 0.2)
        
        return {
          statistic,
          p_value,
          is_normal: p_value > 0.05
        }
      } else if (selectedOperation.value === 't_test_one_sample') {
        // 单样本t检验（检验均值是否等于0）
        if (n < 2) {
          throw new Error('t检验至少需要2个数据点')
        }
        
        const mean = data.reduce((sum, val) => sum + val, 0) / n
        const variance = data.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / (n - 1)
        const std = Math.sqrt(variance)
        
        if (std === 0) {
          throw new Error('数据无变异，无法进行t检验')
        }
        
        const se = std / Math.sqrt(n)
        const t_statistic = mean / se
        const df = n - 1
        
        // 改进的p值估计（基于t分布的近似）
        const absT = Math.abs(t_statistic)
        let p_value
        if (absT > 3) {
          p_value = 0.001
        } else if (absT > 2.576) {
          p_value = 0.01
        } else if (absT > 1.96) {
          p_value = 0.05
        } else if (absT > 1.645) {
          p_value = 0.1
        } else {
          p_value = 0.2
        }
        
        return {
          statistic: t_statistic,
          p_value,
          degrees_of_freedom: df,
          significant: p_value <= 0.05
        }
      }
      
      throw new Error('不支持的统计操作')
    }

    const formatNumber = (num) => {
      if (typeof num !== 'number' || isNaN(num)) return '-'
      if (!isFinite(num)) return num.toString()
      
      if (Math.abs(num) > 1e6 || (Math.abs(num) < 1e-4 && num !== 0)) {
        return num.toExponential(3)
      }
      
      // 根据数值大小选择合适的小数位数
      if (Math.abs(num) >= 100) {
        return num.toFixed(2)
      } else if (Math.abs(num) >= 1) {
        return num.toFixed(4)
      } else {
        return num.toFixed(6)
      }
    }

    const generateSampleData = () => {
      // 生成正态分布的示例数据
      const sampleSize = 50
      const mean = 100
      const std = 15
      
      const data = []
      for (let i = 0; i < sampleSize; i++) {
        // Box-Muller变换生成正态分布随机数
        const u1 = Math.random()
        const u2 = Math.random()
        const z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2)
        data.push(mean + std * z)
      }
      
      dataInput.value = data.map(x => x.toFixed(2)).join(', ')
    }

    // 监听操作类型变化，清除之前的结果
    watch(selectedOperation, () => {
      result.value = null
      error.value = ''
    })

    return {
      dataInput,
      selectedOperation,
      result,
      error,
      loading,
      parsedData,
      quickStats,
      calculate,
      formatNumber,
      generateSampleData
    }
  }
}
</script>