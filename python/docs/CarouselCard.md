# CarouselCard


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**header** | [**HeaderComponent**](HeaderComponent.md) |  | 
**body** | [**BodyComponent**](BodyComponent.md) |  | [optional] 
**buttons** | [**List[ButtonsInner]**](ButtonsInner.md) |  | [optional] [default to []]

## Example

```python
from openping.models.carousel_card import CarouselCard

# TODO update the JSON string below
json = "{}"
# create an instance of CarouselCard from a JSON string
carousel_card_instance = CarouselCard.from_json(json)
# print the JSON string representation of the object
print(CarouselCard.to_json())

# convert the object into a dict
carousel_card_dict = carousel_card_instance.to_dict()
# create an instance of CarouselCard from a dict
carousel_card_from_dict = CarouselCard.from_dict(carousel_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


