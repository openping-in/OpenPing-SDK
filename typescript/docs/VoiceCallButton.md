
# VoiceCallButton

Starts a WhatsApp call to the business. Needs the Calling API enabled.

## Properties

Name | Type
------------ | -------------
`type` | string
`text` | string

## Example

```typescript
import type { VoiceCallButton } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "type": null,
  "text": null,
} satisfies VoiceCallButton

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as VoiceCallButton
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


