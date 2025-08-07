<script>
  import InboxPanel from '$lib/components/InboxPanel.svelte';
</script>

<div class="p-4">
  <h1 class="text-2xl font-bold mb-4">Demo Page</h1>

  <div class="mb-8">
    <h2 class="text-xl font-semibold mb-2">Component Demos</h2>
    <div class="flex gap-4">
        <a href="/demo/paraglide" class="link">Paraglide Demo</a>
        <a href="/demo/lucia" class="link">Lucia Auth Demo</a>
    </div>
  </div>

  <div class="divider"></div>

  <div class="mt-8">
    <h2 class="text-xl font-semibold mb-2">Inbox Panel</h2>
    <InboxPanel />
  </div>
</div>
