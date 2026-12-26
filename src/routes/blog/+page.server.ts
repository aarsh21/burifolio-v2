import type { PageServerLoad } from './$types';

import { getPublishedPosts } from '#lib/server/posts.ts';

export const load = (() => ({
	posts: getPublishedPosts()
})) satisfies PageServerLoad;
