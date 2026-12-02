-- Isolated pilot table. Execute once in a NEW Supabase project, via SQL Editor.
-- No browser or anonymous user may read or write these rows.
begin;
create table if not exists public.kundari_pilot575 (
  key text primary key check (key ~ '^([a-f0-9]{64}\.(account|snapshot)\.json|sessions573\.json|ai650-quota\.json)$'),
  value jsonb not null check (octet_length(value::text) <= 4194304)
);
alter table public.kundari_pilot575 enable row level security;
revoke all on table public.kundari_pilot575 from public, anon, authenticated;
grant select, insert, update, delete on table public.kundari_pilot575 to service_role;
commit;
