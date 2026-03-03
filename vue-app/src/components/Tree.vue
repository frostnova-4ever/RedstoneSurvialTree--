<template>
  <div class="tree-container">
    <div class="tree">
      <ul class="root-ul" v-if="treeData">
        <li>
          <div class="node-content">
            <a href="#" class="active">{{ treeData.name }}</a>
          </div>
          <!-- 根节点的子级容器作为分列容器 -->
          <ul class="column-container" v-if="treeData.children && treeData.children.length">
            <TreeNode 
              v-for="(child, index) in treeData.children" 
              :key="index" 
              :node="child"
            />
          </ul>
        </li>
      </ul>
      <p v-else style="text-align: center; color: #666;">正在加载生电树数据...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import TreeNode from './TreeNode.vue';

const treeData = ref(null);
const emit = defineEmits(['data-loaded']);

// 暴露滚动到节点的方法
const scrollToNode = (nodeName) => {
  // 在 DOM 中查找包含该名称的节点链接
  const links = document.querySelectorAll('.node-content a');
  let targetLink = null;
  
  for (const link of links) {
    if (link.textContent.trim() === nodeName.trim()) {
      targetLink = link;
      break;
    }
  }

  if (targetLink) {
    // 1. 滚动到该位置
    targetLink.scrollIntoView({ behavior: 'smooth', block: 'center' });
    
    // 2. 获取父级容器应用高亮
    const nodeContent = targetLink.closest('.node-content');
    if (nodeContent) {
      nodeContent.classList.add('highlight-flash');
      
      // 3. 3秒后移除高亮
      setTimeout(() => {
        nodeContent.classList.remove('highlight-flash');
      }, 3000);
    }
  }
};

defineExpose({
  scrollToNode
});

onMounted(async () => {
  try {
    const response = await fetch('/data.json');
    const data = await response.json();
    treeData.value = data;
    emit('data-loaded', data);
  } catch (error) {
    console.error('Error loading tree data:', error);
  }
});
</script>
