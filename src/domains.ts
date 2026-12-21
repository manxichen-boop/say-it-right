// 领域与分类的显示名。新增领域/分类时在这里补中英文名（没补也能用，会直接显示英文 key）
export const domains: Record<string, { zh: string; en: string; categories: Record<string, { zh: string; en: string }> }> = {
  ui: {
    zh: '网页 / UI 设计', en: 'Web & UI Design',
    categories: {
      layout: { zh: '布局', en: 'Layout' },
      navigation: { zh: '导航', en: 'Navigation' },
      overlay: { zh: '弹出层', en: 'Overlays' },
      input: { zh: '输入控件', en: 'Inputs' },
      feedback: { zh: '反馈提示', en: 'Feedback' },
      visual: { zh: '视觉风格', en: 'Visual Style' },
      motion: { zh: '动效', en: 'Motion' },
    },
  },
  game: {
    zh: '游戏', en: 'Games',
    categories: {
      'game-feel': { zh: '手感', en: 'Game Feel' },
      camera: { zh: '镜头', en: 'Camera' },
      mechanics: { zh: '机制', en: 'Mechanics' },
      'level-design': { zh: '关卡设计', en: 'Level Design' },
      progression: { zh: '成长与数值', en: 'Progression' },
    },
  },
};

export const label = (d: string, c?: string) => {
  const dom = domains[d];
  if (!c) return dom ?? { zh: d, en: d };
  return dom?.categories[c] ?? { zh: c, en: c };
};
