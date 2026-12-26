<script lang="ts">
	import PageHead from '#lib/components/PageHead.svelte';
	import SectionList from '#lib/components/SectionList.svelte';
	import { workItems } from '#lib/data/work.ts';
</script>

<PageHead
	title="Work"
	description="My engineering work at Senpiper Technologies, Syself and Dcycle Design Studio."
/>

<main>
	<h1 class="mb-8 text-4xl font-bold text-white">
		<span class="mr-2 text-accent">*</span>
		work
	</h1>

	<SectionList items={workItems} showDetails showTitle={false} title="work" />
</main>
