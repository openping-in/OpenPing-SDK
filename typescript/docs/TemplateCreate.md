
# TemplateCreate


## Properties

Name | Type
------------ | -------------
`name` | string
`category` | string
`language` | string
`templateType` | string
`parameterFormat` | string
`subCategory` | string
`messageSendTtlSeconds` | number
`header` | [HeaderComponent](HeaderComponent.md)
`body` | [BodyComponent](BodyComponent.md)
`footer` | [FooterComponent](FooterComponent.md)
`buttons` | [Array&lt;ButtonsInner&gt;](ButtonsInner.md)
`authentication` | [AuthenticationComponent](AuthenticationComponent.md)
`carousel` | [Array&lt;CarouselCard&gt;](CarouselCard.md)
`limitedTimeOffer` | [LimitedTimeOffer](LimitedTimeOffer.md)

## Example

```typescript
import type { TemplateCreate } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "name": null,
  "category": null,
  "language": null,
  "templateType": null,
  "parameterFormat": null,
  "subCategory": null,
  "messageSendTtlSeconds": null,
  "header": null,
  "body": null,
  "footer": null,
  "buttons": null,
  "authentication": null,
  "carousel": null,
  "limitedTimeOffer": null,
} satisfies TemplateCreate

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as TemplateCreate
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


