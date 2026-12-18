
# FlowButton

Opens a published WhatsApp Flow from the template.

## Properties

Name | Type
------------ | -------------
`type` | string
`text` | string
`flowId` | string
`flowAction` | string
`navigateScreen` | string

## Example

```typescript
import type { FlowButton } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "type": null,
  "text": null,
  "flowId": null,
  "flowAction": null,
  "navigateScreen": null,
} satisfies FlowButton

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as FlowButton
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


