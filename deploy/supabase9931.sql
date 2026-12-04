-- Kundari 0.99.31: habilitar copias grandes sin modificar ni borrar las copias anteriores.
-- Ejecutar una vez en el proyecto Supabase existente; luego KUNDARI_LARGE_SYNC=1 en Render.
begin;
create table if not exists public.kundari_snapshot9931_parts (
 owner_key text not null check (owner_key ~ '^[a-f0-9]{64}\.snapshot\.json$'),
 generation text not null check (generation ~ '^[a-f0-9]{64}$'),
 part integer not null check (part >= 0 and part < 200),
 payload text not null check (octet_length(payload) <= 699052),
 primary key (owner_key,generation,part)
);
alter table public.kundari_snapshot9931_parts enable row level security;
revoke all on table public.kundari_snapshot9931_parts from public, anon, authenticated;
grant select,insert,update,delete on table public.kundari_snapshot9931_parts to service_role;
commit;
