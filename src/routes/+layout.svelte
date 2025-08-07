<script lang="ts">
	import '../app.css';
	import LeftPanel from '$lib/components/LeftPanel.svelte';

	let { children } = $props();
</script>

<div class="drawer lg:drawer-open">
	<input id="left-drawer" type="checkbox" class="drawer-toggle" />
	<div class="drawer-content flex flex-col items-center justify-center">
		<!-- Page content here -->
		<label for="left-drawer" class="btn btn-primary drawer-button lg:hidden">Open drawer</label>
		{@render children()}
	</div>
	<div class="drawer-side">
		<label for="left-drawer" aria-label="close sidebar" class="drawer-overlay"></label>
		<div class="bg-base-200 min-h-full">
			<LeftPanel />
		</div>
	</div>
</div>
