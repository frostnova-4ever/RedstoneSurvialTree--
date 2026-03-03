<template>
  <div class="search-container">
    <div class="search-input-wrapper">
      <input
        type="text"
        v-model="searchQuery"
        placeholder="搜索科技节点..."
        @input="handleInput"
        @keydown.down.prevent="moveSelection(1)"
        @keydown.up.prevent="moveSelection(-1)"
        @keydown.enter="selectCurrent"
        @keydown.esc="clearSearch"
        class="search-input"
      />
      <button v-if="searchQuery" @click="clearSearch" class="clear-btn" aria-label="清空搜索">
        <span class="close-icon">&times;</span>
      </button>
    </div>

    <!-- 结果列表 -->
    <ul v-if="results.length > 0" class="search-results">
      <li
        v-for="(result, index) in results"
        :key="result.name"
        :class="{ active: index === selectedIndex }"
        @click="selectResult(result)"
        @mouseenter="selectedIndex = index"
      >
        <span class="result-name">{{ result.name }}</span>
        <span v-if="result.path" class="result-path">{{ result.path }}</span>
      </li>
    </ul>
    
    <!-- 无结果提示 -->
    <div v-if="searchQuery && results.length === 0 && !isTyping" class="no-results">
      未找到相关节点
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onUnmounted } from 'vue';

const props = defineProps({
  treeData: {
    type: Object,
    default: () => ({})
  }
});

const emit = defineEmits(['select']);

const searchQuery = ref('');
const results = ref([]);
const selectedIndex = ref(-1);
const isTyping = ref(false);
let debounceTimer = null;

// 展平树结构以便搜索
function flattenTree(node, path = '', acc = []) {
  if (!node) return acc;
  
  const currentPath = path ? `${path} > ${node.name}` : node.name;
  acc.push({
    name: node.name,
    path: path, // 显示父级路径，不包含自己
    node: node
  });
  
  if (node.children && node.children.length > 0) {
    node.children.forEach(child => flattenTree(child, currentPath, acc));
  }
  return acc;
}

const handleInput = () => {
  isTyping.value = true;
  clearTimeout(debounceTimer);
  
  if (!searchQuery.value.trim()) {
    results.value = [];
    isTyping.value = false;
    return;
  }

  debounceTimer = setTimeout(() => {
    const flatData = flattenTree(props.treeData);
    const query = searchQuery.value.toLowerCase().trim();
    
    results.value = flatData.filter(item => 
      item.name.toLowerCase().includes(query) || 
      (item.node.id && item.node.id.toString().includes(query))
    ).slice(0, 10); // 最多显示10条
    
    selectedIndex.value = results.value.length > 0 ? 0 : -1;
    isTyping.value = false;
  }, 300);
};

const moveSelection = (direction) => {
  if (results.value.length === 0) return;
  selectedIndex.value = (selectedIndex.value + direction + results.value.length) % results.value.length;
};

const selectCurrent = () => {
  if (selectedIndex.value >= 0 && results.value[selectedIndex.value]) {
    selectResult(results.value[selectedIndex.value]);
  }
};

const selectResult = (result) => {
  emit('select', result.node.name);
  clearSearch();
};

const clearSearch = () => {
  searchQuery.value = '';
  results.value = [];
  selectedIndex.value = -1;
};

onUnmounted(() => {
  clearTimeout(debounceTimer);
});
</script>

<style scoped>
.search-container {
  position: relative;
  width: 100%;
  max-width: 400px;
  min-width: 120px;
  z-index: 1001;
}

.search-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.search-input {
  width: 100%;
  padding: 10px 35px 10px 15px;
  font-size: 0.95rem;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  background-color: #f8fafc;
  transition: all 0.2s ease;
  color: #1e293b;
}

.search-input:focus {
  outline: none;
  border-color: #2563eb;
  background-color: white;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
}

.clear-btn {
  position: absolute;
  right: 10px;
  background: none;
  border: none;
  cursor: pointer;
  padding: 5px;
  color: #94a3b8;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.2s;
}

.clear-btn:hover {
  color: #64748b;
}

.close-icon {
  font-size: 1.2rem;
  line-height: 1;
}

.search-results {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 8px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
  max-height: 400px;
  overflow-y: auto;
  list-style: none;
  padding: 6px 0;
}

.search-results li {
  padding: 10px 15px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  transition: background 0.2s;
}

.search-results li.active {
  background-color: #f1f5f9;
}

.result-name {
  font-weight: 600;
  color: #1e293b;
  font-size: 0.9rem;
}

.result-path {
  font-size: 0.75rem;
  color: #64748b;
  margin-top: 2px;
}

.no-results {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 8px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 12px 15px;
  color: #64748b;
  font-size: 0.9rem;
  text-align: center;
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
}

/* 移动端适配 */
@media (max-width: 768px) {
  .search-container {
    max-width: 100%;
    margin-top: 15px;
  }
}
</style>
