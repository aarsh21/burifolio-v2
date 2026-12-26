<script lang="ts">
	import { inView } from 'motion-sv';
	import { cn } from '#lib/utils.ts';

	interface NumberTickerProps {
		value: number;
		startValue?: number;
		direction?: 'up' | 'down';
		delay?: number;
		decimalPlaces?: number;
		class?: string;
	}

	let {
		value,
		startValue = 0,
		direction = 'up',
		delay = 0,
		decimalPlaces = 0,
		class: className
	}: NumberTickerProps = $props();

	let displayValue = $derived(direction === 'down' ? value : startValue);

	// Spring configuration
	const damping = 60;
	const stiffness = 100;

	// Spring physics simulation
	function animateValue(from: number, to: number) {
		let frame: number;
		const startTime = performance.now();
		const duration = 2000; // Duration in ms

		let velocity = 0;
		let position = from;
		const target = to;

		function step(currentTime: number) {
			const elapsed = currentTime - startTime;
			const dt = 16.67 / 1000; // ~60fps in seconds

			// Spring physics
			const springForce = -stiffness * (position - target);
			const dampingForce = -damping * velocity;
			const acceleration = springForce + dampingForce;

			velocity += acceleration * dt;
			position += velocity * dt;

			displayValue = Number(position.toFixed(decimalPlaces));

			// Continue animation if not settled
			const isSettled = Math.abs(velocity) < 0.01 && Math.abs(position - target) < 0.01;
			if (!isSettled && elapsed < duration * 2) {
				frame = requestAnimationFrame(step);
			} else {
				// Ensure final value is exact
				displayValue = Number(target.toFixed(decimalPlaces));
			}
		}

		frame = requestAnimationFrame(step);
		return () => cancelAnimationFrame(frame);
	}

	function watchTicker(node: HTMLSpanElement) {
		let timer: ReturnType<typeof setTimeout>;
		let stopAnimation: (() => void) | undefined;
		const stopWatching = inView(node, () => {
			timer = setTimeout(() => {
				stopAnimation =
					direction === 'down' ? animateValue(value, startValue) : animateValue(startValue, value);
			}, delay * 1000);
		});
		return () => {
			stopWatching();
			clearTimeout(timer);
			stopAnimation?.();
		};
	}
</script>

<span
	{@attach watchTicker}
	class={cn('inline-block tracking-wider text-black tabular-nums dark:text-white', className)}
>
	{Intl.NumberFormat('en-US', {
		minimumFractionDigits: decimalPlaces,
		maximumFractionDigits: decimalPlaces
	}).format(displayValue)}
</span>
