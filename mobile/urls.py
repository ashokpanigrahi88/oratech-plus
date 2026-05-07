from django.urls import path, re_path
from mobile.views import (pricecheck , moveitem , picksalesorder ,
                           salesorderquery, extmovement, newgrn,additemtobatch)
app_name = 'mobile'


urlpatterns = [
    path('pricecheck/', pricecheck.PriceCheckView.as_view(), name='pricecheck'),
    path('moveitem/', moveitem.MoveToPrimaryView.as_view(), name='moveitem'),
    re_path(r'^picksalesorder/$', picksalesorder.SalesOrderPickingView.as_view(), name='picksalesorder'),
    re_path(r'^salesorderquery/$', salesorderquery.SalesOrderQueryView.as_view(), name='salesorderquery'),
    re_path(r'^extmovement/$', extmovement.ExtMovementView.as_view(), name='extmovement'),
    re_path(r'^creategrn/$', newgrn.CreateGRNView.as_view(), name='creategrn'),
    re_path(r'^additemtobatch/$', additemtobatch.AddItemToBatchView.as_view(), name='additemtobatch'),
]

