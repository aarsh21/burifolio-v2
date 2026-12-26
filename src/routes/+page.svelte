<script lang="ts">
	import PageHead from '#lib/components/PageHead.svelte';
	import BlogSection from '#lib/components/BlogSection.svelte';
	import Header from '#lib/components/Header.svelte';
	import LinksSection from '#lib/components/LinksSection.svelte';
	import SectionList from '#lib/components/SectionList.svelte';
	import { featuredProjectItems } from '#lib/data/projects.ts';
	import { workItems } from '#lib/data/work.ts';

	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	const featuredWorkItems = workItems.slice(0, 3);
</script>

<PageHead />

<Header />
<BlogSection posts={data.posts} />
<SectionList items={featuredWorkItems} title="work" viewAllHref="/work" viewAllText="all work" />
<SectionList
	items={featuredProjectItems}
	title="projects"
	viewAllHref="/projects"
	viewAllText="all projects"
/>
<LinksSection />
