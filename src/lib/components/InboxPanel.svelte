<script>
  const messages = [
    {
      id: 1,
      sender: 'Alice',
      avatar: 'https://img.daisyui.com/images/profile/demo/1@94.webp',
      subject: 'Meeting Tomorrow',
      preview: 'Hi team, just a reminder about our meeting tomorrow at 10 AM. Please come prepared.',
      read: false,
    },
    {
      id: 2,
      sender: 'Bob',
      avatar: 'https://img.daisyui.com/images/profile/demo/2@94.webp',
      subject: 'Project Update',
      preview: 'The latest updates for Project Phoenix have been pushed to the main branch.',
      read: true,
    },
    {
      id: 3,
      sender: 'Charlie',
      avatar: 'https://img.daisyui.com/images/profile/demo/3@94.webp',
      subject: 'Lunch Plans?',
      preview: 'Anyone up for lunch today? Thinking of trying that new cafe.',
      read: false,
    },
    {
        id: 4,
        sender: 'Diana',
        avatar: 'https://img.daisyui.com/images/profile/demo/4@94.webp',
        subject: 'Your recent order',
        preview: 'Your order #12345 has been shipped and will arrive by Friday. Thanks for your purchase!',
        read: true,
    }
  ];
</script>

<div class="card bg-base-100 shadow-xl">
  <div class="card-body">
    <h2 class="card-title">Inbox</h2>
    <ul class="list">
      {#each messages as message (message.id)}
        <li class="list-row hover:bg-base-200 rounded-lg p-2 {message.read ? '' : 'font-bold'}">
          <div class="avatar">
            <div class="w-12 rounded-full">
              <img src={message.avatar} alt="Sender's avatar" />
            </div>
          </div>
          <div class="list-col-grow">
            <div class="flex justify-between">
                <span>{message.sender}</span>
                <span class="text-xs opacity-60">2 hours ago</span>
            </div>
            <div>{message.subject}</div>
            <div class="text-xs opacity-60 font-normal">{message.preview}</div>
          </div>
          <div class="flex items-center">
            <button class="btn btn-ghost btn-xs" aria-label="Delete message">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" /></svg>
            </button>
          </div>
        </li>
      {/each}
    </ul>
  </div>
</div>
