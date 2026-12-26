import devtoolsJson from 'vite-plugin-devtools-json';
import tailwindcss from '@tailwindcss/vite';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

import { mdsvex } from 'mdsvex';
import adapter from '@sveltejs/adapter-node';
import { createHighlighter } from 'shiki';

const highlighter = await createHighlighter({
	themes: ['material-theme'],
	langs: [
		'json',
		'javascript',
		'typescript',
		'bash',
		'shell',
		'text',
		'svelte',
		'html',
		'css',
		'python',
		'rust',
		'go',
		'lua',
		'yaml',
		'toml',
		'markdown',
		'diff'
	]
});

export default defineConfig({
	plugins: [
		tailwindcss(),
		mdsvex({
			extensions: ['.svx'],
			templates: { default: '#lib/layouts/BlogPostLayout.svelte' },
			heading_ids: true,
			highlight: (code, { lang, inline }) =>
				inline
					? null
					: highlighter.codeToHtml(code, {
							lang: lang || 'text',
							tabindex: false,
							theme: 'material-theme'
						})
		}),
		sveltekit({ adapter: adapter(), extensions: ['.svelte', '.svx'] }),
		devtoolsJson()
	]
});
