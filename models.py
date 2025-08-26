# Create your models here.
from django.db import models
from django.utils.translation import gettext_lazy as _
from audit_log.models.fields import (CreatingUserField, LastUserField)
from django.db.models.deletion import CASCADE
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
# Create your models here.

#Country model starts from here
class Country(models.Model):
    country_name = models.CharField(max_length=250, verbose_name=_("Country Name"))
    created_by = CreatingUserField(related_name = "CountryCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "CountryUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.country_name
    
    class Meta:
        verbose_name = _("Country")
        verbose_name_plural = _("Country")
        db_table = 'vf_country'
#Country model ends from here
        
#State model starts from here
class State(models.Model):
    state_name = models.CharField(max_length=250, verbose_name=_("State Name"))
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name=_("Country Name"))
    created_by = CreatingUserField(related_name = "StateCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "StateUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.state_name
    
    class Meta:
        verbose_name = _("State")
        verbose_name_plural = _("State")
        db_table = 'vf_state'
#State model ends from here
        
#District model starts from here
class District(models.Model):
    district_name = models.CharField(max_length=250, verbose_name=_("District Name"))
    state = models.ForeignKey(State, on_delete=models.CASCADE, verbose_name=_("State Name"))
    created_by = CreatingUserField(related_name = "DistrictCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "DistrictUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.district_name
    
    class Meta:
        verbose_name = _("District")
        verbose_name_plural = _("District")
        db_table = 'vf_district'
#District model ends from here

#Quantity Type Master model starts from here
class QuantityTypeMaster(models.Model):
    quantity_type_name = models.CharField(max_length=250, verbose_name=_("Quantity Type Name"))
    created_by = CreatingUserField(related_name = "QuantityTypeMasterCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "QuantityTypeMasterUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.quantity_type_name
    
    class Meta:
        verbose_name = _("Quantity Type Master")
        verbose_name_plural = _("Quantity Type Master")
        db_table = 'quantity_type_master'
#Quantity Type Master model ends from here

#Unit Master model starts from here
class UnitMaster(models.Model):
    unit_name = models.CharField(max_length=250, verbose_name=_("Unit Name"))
    created_by = CreatingUserField(related_name = "UnitMasterCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "UnitMasterUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.unit_name
    
    class Meta:
        verbose_name = _("Unit Master")
        verbose_name_plural = _("Unit Master")
        db_table = 'vf_unit_master'
#Unit Master model ends from here

#Grade model starts from here
class Grade(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    grade_name = models.CharField(max_length=250, verbose_name=_("Grade Name"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    created_by = CreatingUserField(related_name = "GradeCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "GradeUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.grade_name
    
    class Meta:
        verbose_name = _("Grade")
        verbose_name_plural = _("Grade")
        db_table = 'vf_grade'
#Grade model ends from here

#Category model starts from here
class Category(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    category_name = models.CharField(max_length=250, verbose_name=_("Category Name"))
    category_type = models.CharField(max_length=250, verbose_name=_("Category Type"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    created_by = CreatingUserField(related_name = "CategoryCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "CategoryUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.category_name
    
    class Meta:
        verbose_name = _("Category")
        verbose_name_plural = _("Category")
        db_table = 'vf_category'
#Category model ends from here

#Packing model starts from here
class Packing(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    packing_name = models.CharField(max_length=250, verbose_name=_("Packing Name"))
    quantity = models.DecimalField(default=False, max_digits=10, decimal_places=2, verbose_name=_("Quantity"))
    quantity_type = models.ForeignKey(QuantityTypeMaster, on_delete=models.CASCADE, verbose_name=_("Quantity Type"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    created_by = CreatingUserField(related_name = "PackingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "PackingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.packing_name
    
    class Meta:
        verbose_name = _("Packing")
        verbose_name_plural = _("Packing")
        db_table = 'vf_packing'
#Packing model ends from here

#Product Type model starts from here
class ProductType(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    name = models.CharField(max_length=250, verbose_name=_("Name"))
    created_by = CreatingUserField(related_name = "ProductTypeCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductTypeUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Product Type")
        verbose_name_plural = _("Product Type")
        db_table = 'vf_product_type'
#Product Type model ends from here

#Product model starts from here
class Product(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    product_name = models.CharField(max_length=250, verbose_name=_("Product Name"))
    product_code = models.CharField(max_length=250, verbose_name=_("Product Code"))
    product_type = models.ForeignKey(ProductType, on_delete=models.CASCADE, verbose_name=_("Product Type"))
    image = models.ImageField(upload_to='product_images/', verbose_name=_("Image"))
    quantity = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name=_("Quantity"))
    quantity_type = models.ForeignKey(QuantityTypeMaster,blank=True, null=True, on_delete=models.CASCADE, verbose_name=_("Quantity Type"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    grade = models.ForeignKey(Grade, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("Grade"))
    category = models.ForeignKey(Category, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("Category"))
    output = models.BooleanField(blank=True , null=True, verbose_name=_("Output"))
    created_by = CreatingUserField(related_name = "ProductCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.product_name
    
    class Meta:
        verbose_name = _("Product")
        verbose_name_plural = _("Product")
        db_table = 'vf_product'
#Product model ends from here

#Expense Type model starts from here
class ExpenseType(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    type = models.CharField(max_length=250, verbose_name=_("Type"))
    created_by = CreatingUserField(related_name = "ExpenseTypeCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ExpenseTypeUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.type
    
    class Meta:
        verbose_name = _("Expense Type")
        verbose_name_plural = _("Expense Type")
        db_table = 'vf_expense_type'
#Expense Type model ends from here

#Status model starts from here
class Status(models.Model):
    status = models.CharField(max_length=250, verbose_name=_("status"))
    created_by = CreatingUserField(related_name = "StatusCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "StatusUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.status
    
    class Meta:
        verbose_name = _("Status")
        verbose_name_plural = _("Status")
        db_table = 'vf_status'
#Status model ends from here

#Department model starts from here
class Department(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"))
    name = models.CharField(max_length=250, verbose_name=_("Name"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    created_by = CreatingUserField(related_name = "DepartmentCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "DepartmentUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Department")
        verbose_name_plural = _("Department")
        db_table = 'vf_department'
#Department model ends from here

#Client Model Start
class Client(models.Model):
    Status_CHOICES = (
        ('', _('Select')),
        ('1', _('Active')),
        ('0', _('In Active')),
    )
     
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"), related_name='fid')
    uid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Uid"), related_name='uid')
    client_name = models.CharField(max_length=250, verbose_name=_("Client Name"))
    country = models.ForeignKey(Country, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("Country"))
    state = models.ForeignKey(State, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("State"))
    district = models.ForeignKey(District, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("District"))
    address = models.TextField(blank=True, null=True, verbose_name=_("Address"))
    pan_number = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Pan Number'))
    aadhaar = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Aadhaar Number'))
    voter_id = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Voter Id'))
    passport = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Passport Number'))
    gst = models.CharField(max_length=250 ,blank=True, null=True,  verbose_name = _('GST'))
    status = models.CharField(max_length=1, choices=Status_CHOICES, verbose_name="Status")
    created_by = CreatingUserField(related_name = "ClientCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ClientUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.client_name
     
    class Meta:
        verbose_name = _("Client")
        verbose_name_plural = _("Client")
        db_table = 'vf_client'
#Client Model End

#Email Template Model Stars from here
class EmailTemplate(models.Model):
    email_code = models.CharField(max_length=10,unique=True, verbose_name=_("Email Code"))
    email_subject = models.TextField(verbose_name=_("Email Subject"))
    email_body = RichTextField(verbose_name=_("Email Body"), help_text=_("Note : Do not change the text inside curly braces {}"))
    bcc = models.TextField(blank=True, null=True, verbose_name=_("BCC"))
    created_by = CreatingUserField(related_name = "EmailTemplateCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "EmailTemplateUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.email_code
    
    class Meta:
        verbose_name = _("Email Template")
        verbose_name_plural = _("Email Template")
        db_table = 'vf_email_template'
#Email Template Model Ends here

#Product Type model starts from here
class FarmCategoryType(models.Model):
    name = models.CharField(max_length=250, verbose_name=_("Name"))
    created_by = CreatingUserField(related_name = "FarmCategoryTypeCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FarmCategoryTypeUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Farm ")
        verbose_name_plural = _("Farm Category Type")
        db_table = 'vf_farm_category_type'
#Product Type model ends from here


#Farms Field Type Model Stars from here
class FarmsFieldType(models.Model):
    field_type  = models.CharField(max_length=250,verbose_name=_("Field Type"))
    created_by = CreatingUserField(related_name = "FarmsFieldTypeCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FarmsFieldTypeUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.field_type

    class Meta:
        verbose_name = _("Farms Field Type")
        verbose_name_plural = _("Farms Field Type")
        db_table = 'vf_farms_field_type'
        
#Farms Field Type Model Ends here
        
#Farms Fields Name Model Stars from here 
class FarmsFieldsName(models.Model):
    Is_Mandatory_Status_CHOICES = (
        ('', _('Select')),
        ('1', _('Yes')),
        ('0', _('No')),
    )
    
    farm_category_type = models.ForeignKey(FarmCategoryType, on_delete=models.CASCADE, verbose_name=_("Farm Category Type"), related_name='fields')
    farm_field_name = models.CharField(max_length=100,verbose_name=_("Farms Field Name"))
    farm_field_label = models.CharField(max_length=100,verbose_name=_("Farms Field Label"))
    farm_field_type  = models.ForeignKey(FarmsFieldType,on_delete=models.CASCADE, verbose_name=_("Farms Field Type"))
    farm_field_length =  models.CharField(max_length=100,verbose_name=_("Farms Field Length"))
    farm_field_is_mandatory = models.CharField(max_length=1, choices=Is_Mandatory_Status_CHOICES, verbose_name="Is Manadatory")
    created_by = CreatingUserField(related_name = "FarmsFieldsNameCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name  = "FarmsFieldsNameUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.farm_field_name
    
    class Meta:
        verbose_name = _("Farms Fields Name")
        verbose_name_plural = _("Farms Fields Name")
        db_table = 'vf_farms_field_name'
        
#Farms Fields Name Model Ends  here
 
#Farm model starts from here
class Farm(models.Model):
    fid = models.ForeignKey(User, on_delete=models.CASCADE, related_name='farm_fid_relation',verbose_name=_("Fid"))
    farm_category = models.ForeignKey(FarmCategoryType, on_delete=models.CASCADE, related_name='farm_category',verbose_name=_("Farm Category Type"))
    farm_name = models.CharField(max_length=250, verbose_name=_("Farm Name"))
    farm_area = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Farm Area"))
    farm_area_type = models.ForeignKey(UnitMaster,blank=True, null=True,  on_delete=models.CASCADE, verbose_name=_("Farm Area Type"))
    farm_manager = models.ForeignKey(User, on_delete=models.CASCADE,  related_name='farm_manager_relation',blank=True, null=True, verbose_name=_("Farm Manager"))
    latitude = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Latitude"))
    longitude = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Longitude"))
    country = models.ForeignKey(Country, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("Country Name"))
    state = models.ForeignKey(State, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("State"))
    district = models.ForeignKey(District, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("District"))
    remarks = models.TextField(blank=True, null=True, verbose_name=_("Remarks"))
    created_by = CreatingUserField(related_name = "FarmCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FarmUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.farm_name
    
    class Meta:
        verbose_name = _("Farm")
        verbose_name_plural = _("Farm")
        db_table = 'vf_farm'
        
#Farm model ends from here

#Farms Additiona lData Model Stars from here
class FarmsAdditionalData(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, verbose_name=_("Farm"))
    field = models.ForeignKey(FarmsFieldsName, on_delete=models.CASCADE, verbose_name=_("Field Id"))
    field_value = models.CharField(max_length=250, blank=True , null=True,verbose_name=_("Field Value"))
    created_by = CreatingUserField(related_name = "FarmsAdditionalDataCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name  = "FarmsAdditionalDataUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.farm.farm_name
    class Meta:
        verbose_name = _("Farms Additional Data")
        verbose_name_plural = _("Farms Additional Data")
        db_table = 'vf_farms_additional_data'
#Farms Additional Data Model Ends here
        
#WareHouse Model Stars from here
class WareHouse(models.Model):
    name = models.CharField(max_length=250,verbose_name=_("Name"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    contact_person_name = models.CharField(max_length=250, verbose_name=_("Contact Person Name"))
    contact_person_email = models.CharField(max_length=250, verbose_name=_("Contact Person Email"))
    contact_person_mobile = models.CharField(max_length=10, verbose_name=_("Contact Person MObile Number"))
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name=_("Country"))
    state = models.ForeignKey(State, on_delete=models.CASCADE, verbose_name=_("State"))
    district = models.ForeignKey(District, on_delete=models.CASCADE, verbose_name=_("District"))
    address_line1 = models.TextField(blank=True, null=True, verbose_name=_("Address Line 1"))
    address_line2 = models.TextField(blank=True, null=True, verbose_name=_("Address Line 2"))
    created_by = CreatingUserField(related_name = "WareHouseCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name  = "WareHouseUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = _("Ware House")
        verbose_name_plural = _("Ware House")
        db_table = 'vf_ware_house'
#WareHouse Model Ends here

#Vendor Model Start
class Vendor(models.Model):
    Status_CHOICES = (
        ('', _('Select')),
        ('1', _('Active')),
        ('0', _('In Active')),
    )
     
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"), related_name='vendor_fid')
    uid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Uid"), related_name='vendor_uid')
    vendor_name = models.CharField(max_length=250, verbose_name=_("Vendor Name"))
    country = models.ForeignKey(Country, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("Country"))
    state = models.ForeignKey(State, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("State"))
    district = models.ForeignKey(District, blank=True , null=True, on_delete=models.CASCADE, verbose_name=_("District"))
    address = models.TextField(blank=True, null=True, verbose_name=_("Address"))
    pan_number = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Pan Number'))
    aadhaar = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Aadhaar Number'))
    voter_id = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Voter Id'))
    passport = models.CharField(max_length=250 ,blank=True, null=True, verbose_name = _('Passport Number'))
    gst = models.CharField(max_length=250 ,blank=True, null=True,  verbose_name = _('GST'))
    status = models.CharField(max_length=1, choices=Status_CHOICES, verbose_name="Status")
    created_by = CreatingUserField(related_name = "VendorCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "VendorUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.vendor_name
     
    class Meta:
        verbose_name = _("Vendor")
        verbose_name_plural = _("Vendor")
        db_table = 'vf_vendor'
#Vendor Model End

#Batch Type Master model starts from here
class BatchTypeMaster(models.Model):
    batch_type_name = models.CharField(max_length=250, verbose_name=_("Batch Type Name"))
    created_by = CreatingUserField(related_name = "BatchTypeMasterCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "BatchTypeMasterrUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.batch_type_name
    
    class Meta:
        verbose_name = _("Batch Type Master")
        verbose_name_plural = _("Batch Type Master")
        db_table = 'vf_batch_type_master'
#Batch Type Master model ends from here

#Farm Batch Mapping model starts from here
class FarmBatchMapping(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, verbose_name=_("Farm"))
    batch_number = models.CharField(max_length=250, verbose_name=_("Batch Number"))
    no_of_hens = models.IntegerField(verbose_name=_("Number Of Hens"))
    age_group = models.CharField(max_length=250, verbose_name=_("Age Group"))
    alive = models.IntegerField(verbose_name=_("Alive"))
    created_by = CreatingUserField(related_name = "FarmBatchMappingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FarmBatchMappingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.batch_number
    
    class Meta:
        verbose_name = _("Farm Batch Mapping")
        verbose_name_plural = _("Farm Batch Mapping")
        db_table = 'vf_farm_batch_mapping'
#Farm Batch Mapping model ends.

#Feed Group Master model starts from here
class FeedGroupMaster(models.Model):
    feed_group_name = models.CharField(max_length=250, verbose_name=_("Feed Group Name"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    fid = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Fid"),)
    created_by = CreatingUserField(related_name = "FeedGroupMasterCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FeedGroupMasterUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.feed_group_name
    
    class Meta:
        verbose_name = _("Feed Group Master")
        verbose_name_plural = _("Feed Group Master")
        db_table = 'vf_feed_group_master'
#Feed Group Master model ends from here


#Feed Group Product Mapping model starts from here
class FeedGroupProductMapping(models.Model):
    feed_group = models.ForeignKey(FeedGroupMaster, on_delete=models.CASCADE, verbose_name=_("Feed Group Name"))
    product_type = models.ForeignKey(ProductType, on_delete=models.CASCADE, verbose_name=_("Product Type"))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product Name"))
    created_by = CreatingUserField(related_name = "FeedGroupProductMappingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "FeedGroupProductMappingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.feed_group.feed_group_name
    
    class Meta:
        verbose_name = _("Feed Group Product Mapping")
        verbose_name_plural = _("Feed Group Product Mapping")
        db_table = 'vf_feed_group_product_mapping'
#Feed Group Product Mapping model ends from here