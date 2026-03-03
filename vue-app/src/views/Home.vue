<template>
  <div class="container">
    <div class="header-section">
      <h1>Minecraft 生电科技树</h1>
      <SearchBar v-if="treeData" :treeData="treeData" @select="handleNodeSelect" />
    </div>
    <Tree ref="treeRef" @data-loaded="onDataLoaded" />
  </div>
</template>

<script setup>
import { ref } from 'vue';
import Tree from '../components/Tree.vue';
import SearchBar from '../components/SearchBar.vue';

const treeRef = ref(null);
const treeData = ref(null);

const onDataLoaded = (data) => {
  treeData.value = data;
};

const handleNodeSelect = (nodeName) => {
  if (treeRef.value) {
    treeRef.value.scrollToNode(nodeName);
  }
};
</script>

<style scoped>
.header-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 60px;
  gap: 20px;
}

h1 {
  margin-bottom: 0 !important;
}

@media (min-width: 768px) {
  .header-section {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    max-width: 1200px;
    margin-left: auto;
    margin-right: auto;
  }
}
</style>
