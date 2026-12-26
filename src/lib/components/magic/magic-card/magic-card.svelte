<script lang="ts">
	import { cn } from '#lib/utils.ts';
	import type { Snippet } from 'svelte';

	interface MagicCardProps {
		/** Card content */
		children?: Snippet;
		/** Additional CSS classes */
		class?: string;
		/** Size of the gradient circle */
		gradientSize?: number;
		/** Color of the gradient overlay */
		gradientColor?: string;
		/** Opacity of the gradient overlay */
		gradientOpacity?: number;
		/** Starting color of the border gradient */
		gradientFrom?: string;
		/** Ending color of the border gradient */
		gradientTo?: string;
	}

	let {
		children,
		class: className,
		gradientSize = 200,
		gradientColor = '#262626',
		gradientOpacity = 0.8,
		gradientFrom = '#9E7AFF',
		gradientTo = '#FE8BBB'
	}: MagicCardProps = $props();

	let pointer = $state<{ x: number; y: number } | null>(null);
	const center = $derived(`${pointer?.x ?? -gradientSize}px ${pointer?.y ?? -gradientSize}px`);
	const borderGradient = $derived(
		`radial-gradient(${gradientSize}px circle at ${center}, ${gradientFrom}, ${gradientTo}, var(--border) 100%)`
	);
	const overlayGradient = $derived(
		`radial-gradient(${gradientSize}px circle at ${center}, ${gradientColor}, transparent 100%)`
	);

	function reset() {
		pointer = null;
	}

	function handlePointerMove(event: PointerEvent) {
		const rect = (event.currentTarget as HTMLElement).getBoundingClientRect();
		pointer = { x: event.clientX - rect.left, y: event.clientY - rect.top };
	}
</script>

<svelte:window onblur={reset} />
<svelte:document onvisibilitychange={reset} />

<div
	class={cn('group relative rounded-[inherit]', className)}
	onpointermove={handlePointerMove}
	onpointerleave={reset}
	onpointerenter={reset}
	role="region"
>
	<div
		class="pointer-events-none absolute inset-0 rounded-[inherit] bg-border duration-300 group-hover:opacity-100"
		style:background={borderGradient}
	></div>
	<div class="absolute inset-px rounded-[inherit] bg-background"></div>
	<div
		class="pointer-events-none absolute inset-px rounded-[inherit] opacity-0 transition-opacity duration-300 group-hover:opacity-100"
		style:background={overlayGradient}
		style:opacity={gradientOpacity}
	></div>
	<div class="relative">
		{#if children}
			{@render children()}
		{/if}
	</div>
</div>
