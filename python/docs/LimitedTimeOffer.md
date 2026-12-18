# LimitedTimeOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 
**has_expiration** | **bool** |  | [optional] [default to True]

## Example

```python
from openping.models.limited_time_offer import LimitedTimeOffer

# TODO update the JSON string below
json = "{}"
# create an instance of LimitedTimeOffer from a JSON string
limited_time_offer_instance = LimitedTimeOffer.from_json(json)
# print the JSON string representation of the object
print(LimitedTimeOffer.to_json())

# convert the object into a dict
limited_time_offer_dict = limited_time_offer_instance.to_dict()
# create an instance of LimitedTimeOffer from a dict
limited_time_offer_from_dict = LimitedTimeOffer.from_dict(limited_time_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


