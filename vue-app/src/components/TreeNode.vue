<template>
  <li v-if="node">
    <div class="node-content" :class="{ 'has-tooltip': node.output || node.reqs }">
      <!-- 切换按钮 -->
      <button 
        v-if="hasChildren" 
        class="toggle-btn" 
        :class="{ expanded: isExpanded }"
        aria-expanded="true"
        type="button"
        @click="toggle"
        :aria-label="`切换 ${node.name} 的子节点`"
      >
        <img src="/icon/arrow-right.svg" alt="" aria-hidden="true">
      </button>
      
      <!-- 链接 -->
      <a 
        :href="node.url || '#'" 
        :class="{ active: true, 'current-doc': isCurrentDoc }"
        @click="handleLinkClick"
      >
        {{ node.name }}
      </a>

      <!-- 悬停预览 (Tooltip) -->
      <div v-if="node.output || node.reqs" class="node-tooltip">
        <div v-if="node.output" class="tooltip-item">
          <span class="tooltip-label">核心产出:</span>
          <span class="tooltip-value">{{ node.output }}</span>
        </div>
        <div v-if="node.reqs" class="tooltip-item">
          <span class="tooltip-label">前置需求:</span>
          <span class="tooltip-value">{{ node.reqs }}</span>
        </div>
      </div>
    </div>

    <!-- 子节点列表 -->
    <ul v-if="hasChildren" v-show="isExpanded">
      <TreeNode 
        v-for="(child, index) in node.children" 
        :key="index" 
        :node="child" 
      />
    </ul>
  </li>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter, useRoute } from 'vue-router';

// 递归组件需要 name
defineOptions({
  name: 'TreeNode'
});

const props = defineProps({
  node: {
    type: Object,
    required: true
  }
});

const router = useRouter();
const route = useRoute();
const isExpanded = ref(true); // 默认展开

const hasChildren = computed(() => {
  return props.node.children && props.node.children.length > 0;
});

const isCurrentDoc = computed(() => {
  return route.name === 'doc' && route.params.name === props.node.name;
});

function toggle() {
  isExpanded.value = !isExpanded.value;
}

function handleLinkClick(e) {
  const nodeName = props.node.name ? props.node.name.trim() : '';
  const href = props.node.url || '#';

  // 统一处理：所有没有外链的节点点击文字时，跳转到由 VitePress 提供的文档页面
  if (href === '#') {
    e.preventDefault();
    // 通过 Vite 代理跳转到 VitePress 服务（5174 端口）
    window.location.href = `/docs/${nodeName}`;
  }
  // 如果 href 不为 '#'，则允许默认行为（例如外链跳转）
}
</script>

<style scoped>
.node-tooltip {
  position: absolute;
  left: 100%;
  top: 50%;
  transform: translateY(-50%);
  margin-left: 6px;
  background-color: #1e293b;
  color: white;
  padding: 10px 14px;
  border-radius: 6px;
  font-size: 0.8125rem;
  white-space: normal;
  word-wrap: break-word;
  z-index: 1000;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  opacity: 0;
  visibility: hidden;
  transition: all 0.2s ease;
  pointer-events: none;
  width: max-content;
  max-width: 260px;
}

/* 小三角形箭头 */
.node-tooltip::before {
  content: '';
  position: absolute;
  right: 100%;
  top: 50%;
  transform: translateY(-50%);
  border-width: 5px;
  border-style: solid;
  border-color: transparent #1e293b transparent transparent;
}

.node-content:hover .node-tooltip {
  opacity: 1;
  visibility: visible;
  margin-left: 4px;
}

.tooltip-item {
  display: flex;
  flex-direction: column;
  margin-bottom: 6px;
}

.tooltip-item:last-child {
  margin-bottom: 0;
}

.tooltip-label {
  color: #94a3b8;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 2px;
}

.tooltip-value {
  color: #f1f5f9;
  font-weight: 500;
}

/* 移动端适配：如果屏幕太窄，将 tooltip 显示在下方 */
@media (max-width: 768px) {
  .node-tooltip {
    left: 0;
    top: 100%;
    transform: none;
    margin-left: 0;
    margin-top: 10px;
  }
  .node-tooltip::before {
    right: auto;
    left: 20px;
    bottom: 100%;
    top: auto;
    border-color: transparent transparent #1e293b transparent;
  }
  .node-content:hover .node-tooltip {
    margin-top: 5px;
  }
}
</style>
