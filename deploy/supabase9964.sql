-- Extensión no destructiva para el galería creativa de Kundari.
-- Conserva datos existentes, privilegios privados y RLS.
begin;
alter table public.kundari_pilot575 drop constraint if exists kundari_pilot575_key_check;
alter table public.kundari_pilot575 add constraint kundari_pilot575_key_check
 check (key ~ '^([a-f0-9]{64}\.(account|snapshot)\.json|sessions573\.json|ai650-quota\.json|pilot900\.json|finance950\.json|support9961\.json|gallery9964\.json)$');
commit;
