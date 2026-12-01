import test from 'node:test';
import assert from 'node:assert/strict';
import {legacyMigrationAllowed577,syncDecision559} from '../public/sync559.js';
const old={notes:2,files:1,audio:0,trash:0,folders:1,cards:0,tasks:0};
test('577 legacy migration rejects a device with missing local data or incomplete metadata',()=>{assert.equal(legacyMigrationAllowed577({...old,notes:3},old),true);for(const k of ['notes','files','folders'])assert.equal(legacyMigrationAllowed577({...old,[k]:0},old),false);assert.equal(legacyMigrationAllowed577(old,{notes:2}),false);assert.equal(legacyMigrationAllowed577(null,old),false);});
test('577 legacy migration still requires deliberate action and never auto overwrites an unverified snapshot',()=>{assert.equal(syncDecision559('a'.repeat(64),{revision:'b'.repeat(64),digest:null,integrity:'legacy-unverified'},null),'legacy');});
