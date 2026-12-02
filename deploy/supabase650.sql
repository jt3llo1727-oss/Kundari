-- Enable the single private AI quota row. Back up existing pilot before applying.
begin;
alter table public.kundari_pilot575 drop constraint if exists kundari_pilot575_key_check;
alter table public.kundari_pilot575 add constraint kundari_pilot575_key_check
 check (key ~ '^([a-f0-9]{64}\.(account|snapshot)\.json|sessions573\.json|ai650-quota\.json)$');
commit;
