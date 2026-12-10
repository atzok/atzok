import test from 'node:test';import assert from 'node:assert/strict';import {slug} from '../fabrica/episodio.mjs';import {checklist} from '../fabrica/checklist.mjs';
test('slug',()=>{assert.equal(slug('E se a Vovó virasse GAMER?!'),'e-se-a-vovo-virasse-gamer');assert.ok(slug('a'.repeat(80)).length<=40)});
test('checklist',()=>{const c=checklist({titulo:'E se a VOVÓ virasse gamer?'});for(const s of ['08:00','não é para crianças','descrição em branco','E se a VOVÓ virasse gamer?','vídeo relacionado'])assert.ok(c.includes(s),s)});
