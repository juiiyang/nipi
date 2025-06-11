<script lang="ts">
	import { enhance } from '$app/forms';
	import type { PageServerData } from './$types';

	let { data }: { data: PageServerData } = $props();
</script>

<div class="min-h-screen bg-gradient-to-br from-primary/5 to-secondary/5" data-theme="tropical">
	<!-- Top Navigation -->
	<div class="navbar bg-base-100 shadow-md">
		<div class="navbar-start">
			<div class="avatar placeholder">
				<div class="bg-primary text-primary-content rounded-full w-10">
					<span class="text-lg font-bold">{data.user.username[0].toUpperCase()}</span>
				</div>
			</div>
		</div>
		
		<div class="navbar-center">
			<h1 class="text-xl font-bold text-base-content">Dashboard</h1>
		</div>
		
		<div class="navbar-end">
			<form method="post" action="?/logout" use:enhance>
				<button class="btn btn-ghost btn-sm">
					<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
						<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
					</svg>
					Sign Out
				</button>
			</form>
		</div>
	</div>

	<!-- Main Content -->
	<div class="container mx-auto px-4 py-8">
		<div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
			<!-- Welcome Card -->
			<div class="lg:col-span-2">
				<div class="card bg-base-100 shadow-xl">
					<div class="card-body">
						<div class="flex items-center gap-4 mb-4">
							<div class="avatar placeholder">
								<div class="bg-gradient-to-r from-primary to-secondary text-primary-content rounded-full w-16">
									<span class="text-2xl font-bold">{data.user.username[0].toUpperCase()}</span>
								</div>
							</div>
							<div>
								<h2 class="card-title text-2xl">Welcome back, {data.user.username}!</h2>
								<p class="text-base-content/70">Great to see you again</p>
							</div>
						</div>
						
						<div class="stats shadow">
							<div class="stat">
								<div class="stat-figure text-primary">
									<svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
										<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
									</svg>
								</div>
								<div class="stat-title">User ID</div>
								<div class="stat-value text-primary">{data.user.id}</div>
								<div class="stat-desc">Your unique identifier</div>
							</div>
						</div>
					</div>
				</div>
			</div>

			<!-- Quick Actions Card -->
			<div class="lg:col-span-1">
				<div class="card bg-base-100 shadow-xl">
					<div class="card-body">
						<h2 class="card-title text-lg mb-4">
							<svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
								<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
							</svg>
							Quick Actions
						</h2>
						
						<div class="space-y-3">
							<button class="btn btn-primary btn-block">
								<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
									<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
								</svg>
								Profile Settings
							</button>
							
							<button class="btn btn-secondary btn-outline btn-block">
								<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
									<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
								</svg>
								View Activity
							</button>
							
							<button class="btn btn-accent btn-outline btn-block">
								<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
									<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" />
									<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
								</svg>
								Preferences
							</button>
						</div>
					</div>
				</div>
			</div>
		</div>

		<!-- Feature Cards -->
		<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mt-8">
			<div class="card bg-gradient-to-br from-primary/10 to-primary/5 border border-primary/20">
				<div class="card-body text-center">
					<div class="text-primary text-4xl mb-2">🔐</div>
					<h3 class="card-title justify-center">Secure Auth</h3>
					<p class="text-base-content/70">Your account is protected with Lucia authentication</p>
				</div>
			</div>
			
			<div class="card bg-gradient-to-br from-secondary/10 to-secondary/5 border border-secondary/20">
				<div class="card-body text-center">
					<div class="text-secondary text-4xl mb-2">⚡</div>
					<h3 class="card-title justify-center">Fast & Modern</h3>
					<p class="text-base-content/70">Built with SvelteKit and optimized for performance</p>
				</div>
			</div>
			
			<div class="card bg-gradient-to-br from-accent/10 to-accent/5 border border-accent/20">
				<div class="card-body text-center">
					<div class="text-accent text-4xl mb-2">🎨</div>
					<h3 class="card-title justify-center">Beautiful UI</h3>
					<p class="text-base-content/70">Styled with DaisyUI and Tailwind CSS</p>
				</div>
			</div>
		</div>

		<!-- Recent Activity -->
		<div class="card bg-base-100 shadow-xl mt-8">
			<div class="card-body">
				<h2 class="card-title">
					<svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
						<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
					</svg>
					Recent Activity
				</h2>
				
				<div class="timeline">
					<div class="timeline-start timeline-box">
						<div class="badge badge-primary badge-sm"></div>
						<div class="ml-2">
							<div class="font-medium">Account created</div>
							<div class="text-sm text-base-content/70">Welcome to the platform!</div>
						</div>
					</div>
					<div class="timeline-middle">
						<div class="timeline-marker bg-primary"></div>
					</div>
					<div class="timeline-end"></div>
					
					<div class="timeline-start"></div>
					<div class="timeline-middle">
						<div class="timeline-marker bg-secondary"></div>
					</div>
					<div class="timeline-end timeline-box">
						<div class="badge badge-secondary badge-sm"></div>
						<div class="ml-2">
							<div class="font-medium">First login</div>
							<div class="text-sm text-base-content/70">Successfully authenticated</div>
						</div>
					</div>
				</div>
			</div>
		</div>
	</div>
</div>
