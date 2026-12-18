# TemplateCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**category** | **str** |  | 
**language** | **str** |  | [optional] [default to 'en_US']
**template_type** | **str** |  | [optional] [default to 'STANDARD']
**parameter_format** | **str** |  | [optional] [default to 'POSITIONAL']
**sub_category** | **str** |  | [optional] 
**message_send_ttl_seconds** | **int** |  | [optional] 
**header** | [**HeaderComponent**](HeaderComponent.md) |  | [optional] 
**body** | [**BodyComponent**](BodyComponent.md) |  | [optional] 
**footer** | [**FooterComponent**](FooterComponent.md) |  | [optional] 
**buttons** | [**List[ButtonsInner]**](ButtonsInner.md) |  | [optional] [default to []]
**authentication** | [**AuthenticationComponent**](AuthenticationComponent.md) |  | [optional] 
**carousel** | [**List[CarouselCard]**](CarouselCard.md) |  | [optional] [default to []]
**limited_time_offer** | [**LimitedTimeOffer**](LimitedTimeOffer.md) |  | [optional] 

## Example

```python
from openping.models.template_create import TemplateCreate

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateCreate from a JSON string
template_create_instance = TemplateCreate.from_json(json)
# print the JSON string representation of the object
print(TemplateCreate.to_json())

# convert the object into a dict
template_create_dict = template_create_instance.to_dict()
# create an instance of TemplateCreate from a dict
template_create_from_dict = TemplateCreate.from_dict(template_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


