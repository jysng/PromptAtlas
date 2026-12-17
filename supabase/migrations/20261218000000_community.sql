-- PromptAtlas community features (feedback, usage stats, submissions, reports, requests).
-- Apply with `supabase db push` (after `supabase link`), or paste into Supabase → SQL Editor → Run. Safe to re-run.
--
-- Security model: the website uses the public (publishable/anon) key. Visitors can only INSERT
-- rows (rate-limited per anonymous browser id) and read aggregate numbers through the
-- get_stats() / list_requests() functions. They can never read raw rows. Admins (users listed in
-- public.admins) can read and moderate everything from /admin/.

create extension if not exists pgcrypto;

-- ---------------------------------------------------------------- admins
create table if not exists public.admins (
  user_id uuid primary key references auth.users (id) on delete cascade,
  created_at timestamptz not null default now()
);
alter table public.admins enable row level security;

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;

drop policy if exists "admins can see themselves" on public.admins;
create policy "admins can see themselves" on public.admins for select to authenticated using (user_id = auth.uid());

-- ---------------------------------------------------------------- rate limiting
-- Trigger argument = max inserts per anonymous client per hour. Also pins created_at to now().
create or replace function public.enforce_rate_limit() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  lim int := tg_argv[0]::int;
  n int;
begin
  new.created_at := now();
  if new.client_id is null then
    raise exception 'client_id is required';
  end if;
  execute format('select count(*) from %I.%I where client_id = $1 and created_at > now() - interval ''1 hour''',
                 tg_table_schema, tg_table_name)
    into n using new.client_id;
  if n >= lim then
    raise exception 'Too many requests, please try again later' using errcode = 'P0001';
  end if;
  return new;
end $$;

-- ---------------------------------------------------------------- tables
create table if not exists public.events (
  id uuid primary key default gen_random_uuid(),
  kind text not null check (kind in ('prompt', 'workflow')),
  slug text not null check (slug ~ '^[a-z0-9-]{1,120}$'),
  action text not null check (action in ('view', 'preview', 'copy', 'copy_step', 'open_claude', 'open_chatgpt')),
  client_id uuid not null,
  created_at timestamptz not null default now()
);
create index if not exists events_slug_idx on public.events (kind, slug);
create index if not exists events_client_idx on public.events (client_id, created_at);
create index if not exists events_created_idx on public.events (created_at);

create table if not exists public.feedback (
  id uuid primary key default gen_random_uuid(),
  kind text not null check (kind in ('prompt', 'workflow')),
  slug text not null check (slug ~ '^[a-z0-9-]{1,120}$'),
  helpful boolean not null,
  reasons text[] not null default '{}' check (cardinality(reasons) <= 6),
  model text check (char_length(model) <= 40),
  comment text check (char_length(comment) <= 1000),
  client_id uuid not null,
  created_at timestamptz not null default now(),
  unique (kind, slug, client_id)
);
create index if not exists feedback_client_idx on public.feedback (client_id, created_at);

create table if not exists public.site_feedback (
  id uuid primary key default gen_random_uuid(),
  kind text not null check (kind in ('idea', 'bug', 'missing', 'other')),
  message text not null check (char_length(message) between 3 and 2000),
  page text check (char_length(page) <= 300),
  status text not null default 'new' check (status in ('new', 'done')),
  client_id uuid not null,
  created_at timestamptz not null default now()
);
create index if not exists site_feedback_client_idx on public.site_feedback (client_id, created_at);

create table if not exists public.submissions (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(title) between 5 and 80),
  description text not null check (char_length(description) between 25 and 220),
  category text not null check (char_length(category) <= 60),
  profession text check (char_length(profession) <= 60),
  body text not null check (char_length(body) between 50 and 12000),
  time_saved text check (char_length(time_saved) <= 20),
  author_name text check (char_length(author_name) <= 60),
  author_url text check (author_url is null or (author_url ~ '^https://' and char_length(author_url) <= 200)),
  notes text check (char_length(notes) <= 1000),
  status text not null default 'pending' check (status in ('pending', 'approved', 'rejected', 'published')),
  moderator_note text,
  slug text,
  pr_url text,
  reviewed_at timestamptz,
  client_id uuid not null,
  created_at timestamptz not null default now()
);
create index if not exists submissions_client_idx on public.submissions (client_id, created_at);
create index if not exists submissions_status_idx on public.submissions (status, created_at);

create table if not exists public.reports (
  id uuid primary key default gen_random_uuid(),
  kind text not null check (kind in ('prompt', 'workflow')),
  slug text not null check (slug ~ '^[a-z0-9-]{1,120}$'),
  issue text not null check (issue in ('typo', 'broken', 'unclear', 'outdated', 'harmful', 'other')),
  message text check (char_length(message) <= 1000),
  status text not null default 'new' check (status in ('new', 'done')),
  client_id uuid not null,
  created_at timestamptz not null default now()
);
create index if not exists reports_client_idx on public.reports (client_id, created_at);

create table if not exists public.requests (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(title) between 8 and 120),
  details text check (char_length(details) <= 1000),
  profession text check (char_length(profession) <= 60),
  status text not null default 'pending' check (status in ('pending', 'open', 'done', 'rejected')),
  client_id uuid not null,
  created_at timestamptz not null default now()
);
create index if not exists requests_client_idx on public.requests (client_id, created_at);

create table if not exists public.request_votes (
  request_id uuid not null references public.requests (id) on delete cascade,
  client_id uuid not null,
  created_at timestamptz not null default now(),
  primary key (request_id, client_id)
);
create index if not exists request_votes_client_idx on public.request_votes (client_id, created_at);

-- ---------------------------------------------------------------- triggers
drop trigger if exists rate_limit on public.events;
create trigger rate_limit before insert on public.events for each row execute function public.enforce_rate_limit('600');
drop trigger if exists rate_limit on public.feedback;
create trigger rate_limit before insert on public.feedback for each row execute function public.enforce_rate_limit('60');
drop trigger if exists rate_limit on public.site_feedback;
create trigger rate_limit before insert on public.site_feedback for each row execute function public.enforce_rate_limit('10');
drop trigger if exists rate_limit on public.submissions;
create trigger rate_limit before insert on public.submissions for each row execute function public.enforce_rate_limit('5');
drop trigger if exists rate_limit on public.reports;
create trigger rate_limit before insert on public.reports for each row execute function public.enforce_rate_limit('20');
drop trigger if exists rate_limit on public.requests;
create trigger rate_limit before insert on public.requests for each row execute function public.enforce_rate_limit('5');
drop trigger if exists rate_limit on public.request_votes;
create trigger rate_limit before insert on public.request_votes for each row execute function public.enforce_rate_limit('60');

-- ---------------------------------------------------------------- row level security
alter table public.events enable row level security;
alter table public.feedback enable row level security;
alter table public.site_feedback enable row level security;
alter table public.submissions enable row level security;
alter table public.reports enable row level security;
alter table public.requests enable row level security;
alter table public.request_votes enable row level security;

create or replace function public.is_open_request(rid uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.requests where id = rid and status = 'open');
$$;

do $$
declare t text;
begin
  foreach t in array array['events', 'feedback', 'site_feedback', 'submissions', 'reports', 'requests', 'request_votes'] loop
    execute format('drop policy if exists "admins manage" on public.%I', t);
    execute format('create policy "admins manage" on public.%I for all to authenticated using (public.is_admin()) with check (public.is_admin())', t);
    execute format('drop policy if exists "anyone can add" on public.%I', t);
  end loop;
end $$;

create policy "anyone can add" on public.events for insert to anon, authenticated with check (true);
create policy "anyone can add" on public.feedback for insert to anon, authenticated with check (true);
create policy "anyone can add" on public.site_feedback for insert to anon, authenticated with check (status = 'new');
create policy "anyone can add" on public.reports for insert to anon, authenticated with check (status = 'new');
create policy "anyone can add" on public.submissions for insert to anon, authenticated
  with check (status = 'pending' and moderator_note is null and slug is null and pr_url is null and reviewed_at is null);
create policy "anyone can add" on public.requests for insert to anon, authenticated with check (status = 'pending');
create policy "anyone can add" on public.request_votes for insert to anon, authenticated with check (public.is_open_request(request_id));

grant usage on schema public to anon, authenticated;
grant insert on public.events, public.feedback, public.site_feedback, public.submissions,
  public.reports, public.requests, public.request_votes to anon, authenticated;
grant select, update, delete on public.events, public.feedback, public.site_feedback, public.submissions,
  public.reports, public.requests, public.request_votes to authenticated;
grant select on public.admins to authenticated;

-- ---------------------------------------------------------------- public read functions
-- Aggregate numbers only; no raw rows or client ids leave the database.
create or replace function public.get_stats()
returns table (kind text, slug text, views int, copies int, opens int, uses_7d int, helpful int, not_helpful int)
language sql stable security definer set search_path = public as $$
  with e as (
    select kind, slug,
      count(*) filter (where action in ('view', 'preview'))::int as views,
      count(*) filter (where action in ('copy', 'copy_step'))::int as copies,
      count(*) filter (where action in ('open_claude', 'open_chatgpt'))::int as opens,
      count(*) filter (where action in ('copy', 'copy_step', 'open_claude', 'open_chatgpt')
                         and created_at > now() - interval '7 days')::int as uses_7d
    from public.events group by kind, slug
  ), f as (
    select kind, slug, count(*) filter (where helpful)::int as helpful, count(*) filter (where not helpful)::int as not_helpful
    from public.feedback group by kind, slug
  )
  select coalesce(e.kind, f.kind), coalesce(e.slug, f.slug), coalesce(e.views, 0), coalesce(e.copies, 0),
         coalesce(e.opens, 0), coalesce(e.uses_7d, 0), coalesce(f.helpful, 0), coalesce(f.not_helpful, 0)
  from e full join f on e.kind = f.kind and e.slug = f.slug;
$$;

create or replace function public.list_requests()
returns table (id uuid, title text, details text, profession text, status text, votes int, created_at timestamptz)
language sql stable security definer set search_path = public as $$
  select r.id, r.title, r.details, r.profession, r.status,
         (select count(*)::int from public.request_votes v where v.request_id = r.id), r.created_at
  from public.requests r
  where r.status in ('open', 'done')
  order by r.status = 'done', 6 desc, r.created_at desc
  limit 200;
$$;

grant execute on function public.get_stats(), public.list_requests() to anon, authenticated;
grant execute on function public.is_admin() to authenticated;

-- ---------------------------------------------------------------- make yourself an admin
-- 1. Open /admin/ on your site and sign in with your email (magic link).
-- 2. Then run (with your email):
--      insert into public.admins (user_id) select id from auth.users where email = 'you@example.com';
