const test = require('node:test')
const assert = require('node:assert/strict')
const { makeModelSharing } = require('../model-sharing.cjs')

test('writes a real model file and sends its URI to the share sheet', async () => {
  const calls = []
  class File {
    constructor(path, name) { this.uri = `${path}/${name}` }
    writeSync(value) { this.value = value }
    textSync() { return this.value }
  }
  const sharing = { isAvailableAsync: async () => true, shareAsync: async (...args) => calls.push(args) }
  const bridge = makeModelSharing({ File, Paths: { cache: 'file:///cache' }, Sharing: sharing, Alert: { alert() { throw Error('unexpected alert') } }, now: () => 123 })
  assert.equal(await bridge.shareModel('<roblox version="4"></roblox>'), true)
  assert.equal(calls[0][0], 'file:///cache/BloodStudio_123_0.rbxmx')
  assert.equal(calls[0][1].mimeType, 'application/xml')
  await bridge.shareModel('<roblox version="4"></roblox>')
  assert.notEqual(calls[0][0], calls[1][0])
})

test('does not attempt sharing if unavailable or the written file is incomplete', async () => {
  let shared = 0, errors = 0
  class File { writeSync() {} textSync() { return 'incomplete' } }
  const Sharing = { isAvailableAsync: async () => true, shareAsync: async () => shared++ }
  const bridge = makeModelSharing({ File, Paths: { cache: 'cache' }, Sharing, Alert: { alert: () => errors++ } })
  assert.equal(await bridge.shareModel('<roblox version="4"></roblox>'), false)
  Sharing.isAvailableAsync = async () => false
  assert.equal(await bridge.shareModel('<roblox version="4"></roblox>'), false)
  assert.equal(shared, 0)
  assert.equal(errors, 2)
})
