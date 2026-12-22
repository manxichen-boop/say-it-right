// 吉祥物 Marky（一只垫着碟子、冒着热气的茶杯），用字符画出来。返回 HTML 字符串，Astro 组件和客户端脚本都能用。
export type Mood = 'idle' | 'happy' | 'puzzled';
const FACE: Record<Mood, string> = { idle: '°ω°', happy: '^ω^', puzzled: 'o_O' };
export const marky = (size = 14, mood: Mood = 'idle', label = '') => {
  const a11y = label ? `role="img" aria-label="${label}"` : 'aria-hidden="true"';
  const face = mood === 'puzzled'
    ? `<b class="mk-f">${FACE.puzzled}</b>`
    : `<b class="mk-f"><i class="mk-o">${FACE[mood]}</i><i class="mk-c">-ω-</i></b>`;
  return `<pre class="marky" ${a11y} style="font-size:${size}px"><span class="mk-s"> ~ ~ ~  </span>\n_______ \n\\ ${face} /)\n '---'  \n======= </pre>`;
};
