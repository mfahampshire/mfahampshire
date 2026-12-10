import { getCollection } from 'astro:content';

export async function publishedPosts() {
  const posts = await getCollection('blog', (post) => !post.data.draft);
  return posts.sort((a, b) => b.data.date.getTime() - a.data.date.getTime());
}

export const isoDate = (date: Date) => date.toISOString().slice(0, 10);
