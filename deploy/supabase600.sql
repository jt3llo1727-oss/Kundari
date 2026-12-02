-- Kundari 0.60.0: non-destructive expansion of the existing private pilot.
-- Run in the existing pilot project AFTER exporting a verified private backup.
-- No new table, no data copies, no changes to keys, RLS, or grants.
begin;
alter table public.kundari_pilot575
  drop constraint if exists kundari_pilot575_value_limit600;
alter table public.kundari_pilot575
  add constraint kundari_pilot575_value_limit600
  check (octet_length(value::text) <= 33554432);
-- Original unnamed inline CHECK from supabase575.sql receives this name in PostgreSQL.
alter table public.kundari_pilot575
  drop constraint if exists kundari_pilot575_value_check;
commit;
-- Verify the constraints (if an equivalent old CHECK has another name, inspect it
-- before enabling the larger request limit; do not remove unrelated constraints).
select conname, pg_get_constraintdef(oid) as definition
from pg_constraint where conrelid = 'public.kundari_pilot575'::regclass and contype = 'c';
