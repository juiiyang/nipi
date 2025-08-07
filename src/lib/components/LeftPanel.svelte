<script lang="ts">
  const mainFolders = ['Inbox', 'Sent', 'Drafts', 'Spam'];
  const userFolders = ['Personal', 'Work', 'Travel', 'Receipts'];
</script>

<div class="p-4">
  <h2 class="text-lg font-semibold mb-4">Folders</h2>

  <!-- Top part: Main folders -->
  <ul class="menu bg-base-100 w-56 p-2 rounded-box">
    <li class="menu-title">
      <span>Main</span>
    </li>
    {#each mainFolders as folder}
      <li><a>{folder}</a></li>
    {/each}
  </ul>

  <!-- Middle part: User's folders -->
  <div class="divider"></div>
  <ul class="menu bg-base-100 w-56 p-2 rounded-box">
    <li class="menu-title">
      <span>My Folders</span>
    </li>
    {#each userFolders as folder}
      <li><a>{folder}</a></li>
    {/each}
  </ul>

    <!-- Bottom part: User info -->
    <div class="absolute bottom-0 w-full left-0 p-4">
        <div class="divider"></div>
        <div class="flex items-center space-x-4">
            <div class="avatar online">
                <div class="w-10 h-10 rounded-full">
                    <img src="https://img.daisyui.com/images/profile/demo/1@94.webp" alt="User avatar" />
                </div>
            </div>
            <div>
                <div class="font-bold">John Doe</div>
                <div class="text-sm opacity-50">john.doe@example.com</div>
            </div>
        </div>
    </div>
</div>
