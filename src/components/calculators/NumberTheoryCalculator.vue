<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">数论计算器</h2>
      <p class="text-gray-600">质数判断、因数分解、组合数学、模运算等数论功能</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 计算器主体 -->
      <div class="space-y-6">
        <!-- 数字输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">输入数字</label>
          <input
            v-model.number="inputNumber"
            type="number"
            min="1"
            placeholder="输入正整数"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <div class="mt-2 text-xs text-gray-500">
            支持范围: 1 - 10,000,000
          </div>
        </div>

        <!-- 第二个数字输入（某些操作需要） -->
        <div v-if="needSecondNumber" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">第二个数字</label>
          <input
            v-model.number="secondNumber"
            type="number"
            min="1"
            placeholder="输入正整数"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
        </div>

        <!-- 操作选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">数论操作</label>
          <div class="grid grid-cols-2 gap-2">
            <button
              v-for="op in operations"
              :key="op.value"
              @click="selectedOperation = op.value"
              :class="[
                'text-xs px-3 py-2 rounded border transition-colors text-left',
                selectedOperation === op.value 
                  ? 'bg-primary-500 text-white border-primary-500' 
                  : 'bg-white text-gray-700 border-gray-300 hover:bg-gray-50'
              ]"
            >
              {{ op.name }}
            </button>
          </div>
        </div>

        <!-- 组合数学参数 -->
        <div v-if="selectedOperation === 'combination' || selectedOperation === 'permutation'" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">组合数学参数</label>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-xs text-gray-600 mb-1">n (总数)</label>
              <input
                v-model.number="combinationN"
                type="number"
                min="0"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">r (选择数)</label>
              <input
                v-model.number="combinationR"
                type="number"
                min="0"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>
        </div>

        <!-- 计算按钮 -->
        <button
          @click="calculate"
          :disabled="!inputNumber || loading"
          class="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '计算中...' : '计算' }}
        </button>

        <!-- 快速操作 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-3">快速操作</h3>
          <div class="grid grid-cols-3 gap-2">
            <button
              @click="generatePrime"
              class="text-xs bg-blue-500 text-white px-2 py-1 rounded hover:bg-blue-600 transition-colors"
            >
              生成质数
            </button>
            <button
              @click="generateFibonacci"
              class="text-xs bg-green-500 text-white px-2 py-1 rounded hover:bg-green-600 transition-colors"
            >
              斐波那契
            </button>
            <button
              @click="generatePerfect"
              class="text-xs bg-purple-500 text-white px-2 py-1 rounded hover:bg-purple-600 transition-colors"
            >
              完全数
            </button>
          </div>
        </div>
      </div>

      <!-- 结果显示 -->
      <div class="space-y-6">
        <!-- 计算结果 -->
        <div v-if="result" class="bg-white border rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-4">计算结果</h3>
          
          <!-- 质数判断结果 -->
          <div v-if="selectedOperation === 'prime_check'" class="space-y-3">
            <div class="text-center p-4 rounded" :class="result.is_prime ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'">
              <div class="text-2xl font-bold">{{ inputNumber }}</div>
              <div class="text-lg">{{ result.is_prime ? '是质数' : '不是质数' }}</div>
            </div>
            <div v-if="!result.is_prime && result.smallest_factor" class="bg-gray-50 p-3 rounded">
              <div class="text-sm text-gray-600">最小因子: {{ result.smallest_factor }}</div>
            </div>
          </div>

          <!-- 因数分解结果 -->
          <div v-else-if="selectedOperation === 'factorization'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded">
              <h4 class="text-sm font-medium text-gray-700 mb-2">质因数分解</h4>
              <div class="font-mono text-lg">
                {{ inputNumber }} = {{ formatFactorization(result.factors) }}
              </div>
            </div>
            <div class="bg-blue-50 p-3 rounded">
              <h4 class="text-sm font-medium text-gray-700 mb-2">所有因子</h4>
              <div class="flex flex-wrap gap-1">
                <span v-for="factor in getAllFactors(result.factors)" :key="factor" 
                      class="bg-white px-2 py-1 rounded text-sm font-mono">
                  {{ factor }}
                </span>
              </div>
            </div>
          </div>

          <!-- 最大公约数/最小公倍数结果 -->
          <div v-else-if="selectedOperation === 'gcd' || selectedOperation === 'lcm'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded text-center">
              <div class="text-sm text-gray-600 mb-1">
                {{ selectedOperation === 'gcd' ? '最大公约数' : '最小公倍数' }}
              </div>
              <div class="text-2xl font-mono font-bold">{{ result[selectedOperation] }}</div>
              <div class="text-sm text-gray-600 mt-1">
                {{ selectedOperation === 'gcd' ? 'GCD' : 'LCM' }}({{ inputNumber }}, {{ secondNumber }})
              </div>
            </div>
          </div>

          <!-- 阶乘结果 -->
          <div v-else-if="selectedOperation === 'factorial'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded text-center">
              <div class="text-sm text-gray-600 mb-1">阶乘</div>
              <div class="font-mono text-lg break-all">{{ inputNumber }}! = {{ result.factorial }}</div>
            </div>
          </div>

          <!-- 斐波那契结果 -->
          <div v-else-if="selectedOperation === 'fibonacci'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded text-center">
              <div class="text-sm text-gray-600 mb-1">斐波那契数</div>
              <div class="font-mono text-lg">F({{ inputNumber }}) = {{ result.fibonacci }}</div>
            </div>
          </div>

          <!-- 组合/排列结果 -->
          <div v-else-if="selectedOperation === 'combination' || selectedOperation === 'permutation'" class="space-y-3">
            <div class="bg-gray-50 p-4 rounded text-center">
              <div class="text-sm text-gray-600 mb-1">
                {{ selectedOperation === 'combination' ? '组合数' : '排列数' }}
              </div>
              <div class="font-mono text-lg">
                {{ selectedOperation === 'combination' ? 'C' : 'P' }}({{ combinationN }}, {{ combinationR }}) = {{ result }}
              </div>
            </div>
          </div>

          <!-- 其他结果 -->
          <div v-else class="bg-gray-50 p-4 rounded">
            <pre class="text-sm">{{ JSON.stringify(result, null, 2) }}</pre>
          </div>
        </div>

        <!-- 错误信息 -->
        <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-red-800 mb-2">错误</h3>
          <p class="text-red-600">{{ error }}</p>
        </div>

        <!-- 计算历史 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">计算历史</h3>
          <div class="space-y-2 max-h-64 overflow-y-auto">
            <div 
              v-for="(item, index) in history" 
              :key="index"
              class="bg-white p-3 rounded border"
            >
              <div class="text-sm text-gray-600 mb-1">{{ item.operation }}</div>
              <div class="font-mono text-sm">{{ item.expression }} = {{ item.result }}</div>
            </div>
            <div v-if="history.length === 0" class="text-gray-500 text-center py-4">
              暂无计算历史
            </div>
          </div>
          <button 
            @click="clearHistory" 
            v-if="history.length > 0"
            class="mt-3 w-full bg-red-500 text-white py-2 rounded hover:bg-red-600 transition-colors"
          >
            清除历史
          </button>
        </div>

        <!-- 数论知识 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">数论知识</h3>
          <div class="space-y-2 text-sm text-gray-700">
            <div><strong>质数:</strong> 只能被1和自身整除的大于1的自然数</div>
            <div><strong>完全数:</strong> 等于其所有真因子之和的正整数</div>
            <div><strong>最大公约数:</strong> 两个数的最大公共因子</div>
            <div><strong>最小公倍数:</strong> 两个数的最小公共倍数</div>
            <div><strong>斐波那契数列:</strong> F(n) = F(n-1) + F(n-2)</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'NumberTheoryCalculator',
  setup() {
    const inputNumber = ref(null)
    const secondNumber = ref(null)
    const selectedOperation = ref('prime_check')
    const combinationN = ref(5)
    const combinationR = ref(2)
    const result = ref(null)
    const error = ref('')
    const loading = ref(false)
    const history = ref([])

    const operations = [
      { value: 'prime_check', name: '质数判断', needSecond: false },
      { value: 'factorization', name: '质因数分解', needSecond: false },
      { value: 'gcd', name: '最大公约数', needSecond: true },
      { value: 'lcm', name: '最小公倍数', needSecond: true },
      { value: 'factorial', name: '阶乘', needSecond: false },
      { value: 'fibonacci', name: '斐波那契数', needSecond: false },
      { value: 'combination', name: '组合数C(n,r)', needSecond: false },
      { value: 'permutation', name: '排列数P(n,r)', needSecond: false }
    ]

    const needSecondNumber = computed(() => {
      const op = operations.find(op => op.value === selectedOperation.value)
      return op?.needSecond || false
    })

    const calculate = async () => {
      if (!inputNumber.value || inputNumber.value < 1) {
        error.value = '请输入有效的正整数'
        return
      }

      if (inputNumber.value > 10000000) {
        error.value = '数字过大，请输入小于10,000,000的数字'
        return
      }

      loading.value = true
      error.value = ''
      result.value = null

      try {
        let requestData = {
          expression: inputNumber.value.toString(),
          variables: { operation: selectedOperation.value }
        }

        if (needSecondNumber.value && secondNumber.value) {
          requestData.variables.second_number = secondNumber.value
        }

        if (selectedOperation.value === 'combination' || selectedOperation.value === 'permutation') {
          requestData = {
            expression: combinationN.value.toString(),
            variables: { 
              operation: selectedOperation.value,
              r: combinationR.value
            }
          }
        }

        // 尝试调用后端API
        const response = await fetch('/api/calculate/number-theory', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(requestData)
        })

        if (!response.ok) {
          throw new Error('数论计算服务暂不可用，使用本地计算')
        }

        const data = await response.json()
        result.value = data.result

        // 添加到历史记录
        addToHistory()
      } catch (err) {
        // 使用本地计算作为备选
        try {
          result.value = calculateLocally()
          addToHistory()
        } catch (localErr) {
          error.value = `计算错误: ${localErr.message}`
        }
      } finally {
        loading.value = false
      }
    }

    const calculateLocally = () => {
      const num = inputNumber.value

      switch (selectedOperation.value) {
        case 'prime_check':
          const isPrime = isPrimeNumber(num)
          return {
            number: num,
            is_prime: isPrime,
            smallest_factor: isPrime ? null : findSmallestFactor(num),
            operation: '质数判断'
          }

        case 'factorization':
          return {
            number: num,
            factors: primeFactorization(num),
            operation: '质因数分解'
          }

        case 'gcd':
          if (!secondNumber.value) throw new Error('需要第二个数字')
          return {
            numbers: [num, secondNumber.value],
            gcd: gcd(num, secondNumber.value),
            operation: '最大公约数'
          }

        case 'lcm':
          if (!secondNumber.value) throw new Error('需要第二个数字')
          return {
            numbers: [num, secondNumber.value],
            lcm: lcm(num, secondNumber.value),
            operation: '最小公倍数'
          }

        case 'factorial':
          if (num > 20) throw new Error('阶乘计算超出范围，请输入小于等于20的数字')
          return {
            number: num,
            factorial: factorial(num),
            operation: '阶乘'
          }

        case 'fibonacci':
          if (num > 50) throw new Error('斐波那契计算超出范围，请输入小于等于50的数字')
          return {
            index: num,
            fibonacci: fibonacci(num),
            operation: '斐波那契数'
          }

        case 'combination':
          if (combinationR.value > combinationN.value) throw new Error('r不能大于n')
          return combination(combinationN.value, combinationR.value)

        case 'permutation':
          if (combinationR.value > combinationN.value) throw new Error('r不能大于n')
          return permutation(combinationN.value, combinationR.value)

        default:
          throw new Error('不支持的操作')
      }
    }

    // 数论算法实现
    const isPrimeNumber = (n) => {
      if (n < 2) return false
      if (n === 2) return true
      if (n % 2 === 0) return false
      
      for (let i = 3; i * i <= n; i += 2) {
        if (n % i === 0) return false
      }
      return true
    }

    const findSmallestFactor = (n) => {
      if (n % 2 === 0) return 2
      for (let i = 3; i * i <= n; i += 2) {
        if (n % i === 0) return i
      }
      return n
    }

    const primeFactorization = (n) => {
      const factors = {}
      let num = n
      
      // 处理2的因子
      while (num % 2 === 0) {
        factors[2] = (factors[2] || 0) + 1
        num /= 2
      }
      
      // 处理奇数因子
      for (let i = 3; i * i <= num; i += 2) {
        while (num % i === 0) {
          factors[i] = (factors[i] || 0) + 1
          num /= i
        }
      }
      
      // 如果num大于2，则它是一个质因子
      if (num > 2) {
        factors[num] = 1
      }
      
      return factors
    }

    const gcd = (a, b) => {
      while (b !== 0) {
        [a, b] = [b, a % b]
      }
      return a
    }

    const lcm = (a, b) => {
      return (a * b) / gcd(a, b)
    }

    const factorial = (n) => {
      if (n === 0 || n === 1) return 1
      let result = 1
      for (let i = 2; i <= n; i++) {
        result *= i
      }
      return result
    }

    const fibonacci = (n) => {
      if (n <= 1) return n
      let a = 0, b = 1
      for (let i = 2; i <= n; i++) {
        [a, b] = [b, a + b]
      }
      return b
    }

    const combination = (n, r) => {
      if (r > n || r < 0) return 0
      if (r === 0 || r === n) return 1
      
      r = Math.min(r, n - r) // 利用对称性
      let result = 1
      for (let i = 0; i < r; i++) {
        result = result * (n - i) / (i + 1)
      }
      return Math.round(result)
    }

    const permutation = (n, r) => {
      if (r > n || r < 0) return 0
      let result = 1
      for (let i = 0; i < r; i++) {
        result *= (n - i)
      }
      return result
    }

    // 辅助函数
    const formatFactorization = (factors) => {
      return Object.entries(factors)
        .map(([prime, count]) => count === 1 ? prime : `${prime}^${count}`)
        .join(' × ')
    }

    const getAllFactors = (primeFactors) => {
      const factors = [1]
      
      for (const [prime, count] of Object.entries(primeFactors)) {
        const newFactors = []
        for (let i = 1; i <= count; i++) {
          const power = Math.pow(parseInt(prime), i)
          for (const factor of factors) {
            newFactors.push(factor * power)
          }
        }
        factors.push(...newFactors)
      }
      
      return [...new Set(factors)].sort((a, b) => a - b)
    }

    const addToHistory = () => {
      let expression = ''
      let resultStr = ''
      
      if (selectedOperation.value === 'combination') {
        expression = `C(${combinationN.value}, ${combinationR.value})`
        resultStr = result.value.toString()
      } else if (selectedOperation.value === 'permutation') {
        expression = `P(${combinationN.value}, ${combinationR.value})`
        resultStr = result.value.toString()
      } else if (needSecondNumber.value) {
        expression = `${inputNumber.value}, ${secondNumber.value}`
        resultStr = result.value[selectedOperation.value]?.toString() || JSON.stringify(result.value)
      } else {
        expression = inputNumber.value.toString()
        resultStr = typeof result.value === 'object' ? 
          (result.value.is_prime !== undefined ? (result.value.is_prime ? '是质数' : '不是质数') : JSON.stringify(result.value)) :
          result.value.toString()
      }
      
      const historyItem = {
        operation: operations.find(op => op.value === selectedOperation.value)?.name || selectedOperation.value,
        expression,
        result: resultStr,
        timestamp: new Date().toLocaleString()
      }
      
      history.value.unshift(historyItem)
      if (history.value.length > 20) {
        history.value.pop()
      }
      
      saveHistory()
    }

    const generatePrime = () => {
      // 生成一个随机质数
      const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
      inputNumber.value = primes[Math.floor(Math.random() * primes.length)]
      selectedOperation.value = 'prime_check'
    }

    const generateFibonacci = () => {
      inputNumber.value = Math.floor(Math.random() * 20) + 1
      selectedOperation.value = 'fibonacci'
    }

    const generatePerfect = () => {
      // 完全数：6, 28, 496, 8128
      const perfectNumbers = [6, 28, 496, 8128]
      inputNumber.value = perfectNumbers[Math.floor(Math.random() * perfectNumbers.length)]
      selectedOperation.value = 'factorization'
    }

    const clearHistory = () => {
      history.value = []
      localStorage.removeItem('number_theory_history')
    }

    const saveHistory = () => {
      localStorage.setItem('number_theory_history', JSON.stringify(history.value))
    }

    const loadHistory = () => {
      const saved = localStorage.getItem('number_theory_history')
      if (saved) {
        history.value = JSON.parse(saved)
      }
    }

    // 监听操作变化
    watch(selectedOperation, () => {
      result.value = null
      error.value = ''
    })

    // 初始化
    loadHistory()

    return {
      inputNumber,
      secondNumber,
      selectedOperation,
      combinationN,
      combinationR,
      result,
      error,
      loading,
      history,
      operations,
      needSecondNumber,
      calculate,
      formatFactorization,
      getAllFactors,
      generatePrime,
      generateFibonacci,
      generatePerfect,
      clearHistory
    }
  }
}
</script>