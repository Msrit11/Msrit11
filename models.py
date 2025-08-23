from django.db import models
from django.utils.translation import gettext_lazy as _
from audit_log.models.fields import (CreatingUserField, LastUserField)
from django.template.defaultfilters import default
from django.db.models.deletion import CASCADE
from ckeditor.fields import RichTextField
from django.core.validators import MaxValueValidator
from patient.models import Patient
from master.models import (DiscountReason, GroupCategory, PaymentType, Organisation, Category, PackageType, Brand, Packing , Country, State, City, Generic, ManufactureMaster, Molecule, Rack, GenericComposition, Unit)
from services.models import Coupons
from django.contrib.auth.models import User
import barcode
from barcode.writer import ImageWriter
from io import BytesIO
from django_resized import ResizedImageField
from django.core.files import File

'''Product Model Starts Here'''
class Product(models.Model):
    brand_name = models.CharField(max_length=250, verbose_name=_("Brand Name"))
    manufacturer = models.ForeignKey(ManufactureMaster, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Manufacturer")
    group = models.ForeignKey(GroupCategory, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Group Category")
    category = models.ForeignKey(Category, on_delete=models.CASCADE,blank=True, null=True, verbose_name=_("Category"))
    package_type = models.ForeignKey(PackageType, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Package Type")
    packing = models.ForeignKey(Packing, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Packing")
    quantity = models.IntegerField(default=1,verbose_name="Quantity")
    qty = models.IntegerField(default=0,blank=True, null=True,verbose_name="Stock Quantity")
    reorder_qty = models.IntegerField(default=0,blank=True, null=True,verbose_name="Reorder Quantity")
    sold_qty = models.IntegerField(default=0,blank=True, null=True,verbose_name="Sold Quantity")
    available_qty = models.IntegerField(default=0,blank=True, null=True,verbose_name="Available Quantity")
    gst = models.IntegerField(default=0,blank=True, null=True,verbose_name="gst")
    org_group = models.ForeignKey(Organisation, blank=True, null=True, on_delete=models.CASCADE, verbose_name=_("Organisation"))
    created_by = CreatingUserField(related_name = "ProductCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    
    def __str__(self):
        return self.brand_name

    class Meta:
        verbose_name_plural = "Product"
        db_table = 'bf_product'
'''Product Model Ends Here'''

'''Product Batch Mapping model starts from here'''
class ProductBatchMapping(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"),related_name="product_batch_mapping")
    batch_no = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Batch No"))
    mrp = models.IntegerField(default=0,blank=True, null=True,verbose_name="Mrp")
    msp = models.IntegerField(default=0,blank=True, null=True,verbose_name="Msp")
    manf_date = models.DateField(verbose_name=_("Manf Date"))
    exp_date = models.DateField(verbose_name=_("Exp Date"))
    qty = models.IntegerField(default=0,blank=True, null=True,verbose_name="Quantity")
    purchase_price = models.IntegerField(default=0,blank=True, null=True,verbose_name="Purchase Price")
    rack = models.ForeignKey(Rack, on_delete=models.CASCADE, blank=True, null=True, verbose_name=_("Rack"))
    qr_code = ResizedImageField(size=[300, 300],upload_to='images/', blank=True,verbose_name=_("QR Code"))
    created_by = CreatingUserField(related_name = "ProductBatchMappingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductBatchMappingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    cgst = models.DecimalField(max_digits=5, decimal_places=2, default=0, blank=True, null=True, verbose_name=_("CGST (%)"))
    sgst = models.DecimalField(max_digits=5, decimal_places=2, default=0, blank=True, null=True, verbose_name=_("SGST (%)"))
    igst = models.DecimalField(max_digits=5, decimal_places=2, default=0, blank=True, null=True, verbose_name=_("IGST (%)"))
    
    def __str__(self):
        return self.batch_no

    def save(self, *args, **kwargs):
        # Track if this is a new instance or an update
        is_new = self.pk is None
        old_qty = 0
        
        if not is_new:
            # Get the old quantity before saving to calculate the difference
            try:
                old_instance = ProductBatchMapping.objects.get(pk=self.pk)
                old_qty = old_instance.qty or 0
            except ProductBatchMapping.DoesNotExist:
                old_qty = 0
        
        # Generate barcode
        COD128 = barcode.get_barcode_class('code128')
        rv = BytesIO()
        code = COD128(f'{self.product.brand_name}/{self.batch_no}', writer=ImageWriter()).write(rv)
        self.qr_code.save(f'{self.product.brand_name}{self.batch_no}.png' ,File(rv), save=False)
        
        # Save the instance first
        result = super().save(*args, **kwargs)
        
        # Update product stock quantity
        current_qty = self.qty or 0
        qty_difference = current_qty - old_qty
        
        if qty_difference != 0:
            # Update the product's stock quantity
            self.product.qty = (self.product.qty or 0) + qty_difference
            # Also update available quantity
            self.product.available_qty = (self.product.available_qty or 0) + qty_difference
            self.product.save(update_fields=['qty', 'available_qty'])
        
        return result

    def delete(self, *args, **kwargs):
        # Before deleting, subtract the batch quantity from product stock
        batch_qty = self.qty or 0
        if batch_qty > 0:
            self.product.qty = max(0, (self.product.qty or 0) - batch_qty)
            self.product.available_qty = max(0, (self.product.available_qty or 0) - batch_qty)
            self.product.save(update_fields=['qty', 'available_qty'])
        
        return super().delete(*args, **kwargs)

    @property
    def total_gst_percent(self):
        return (self.cgst or 0) + (self.sgst or 0) + (self.igst or 0)
        
    class Meta:
        verbose_name_plural = "Product Batch Mapping"
        db_table = 'bf_product_batch_mapping'

'''Product Batch Mapping model ends from here'''

'''Patient Product model starts from here'''
class PatientProduct(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, verbose_name=_("Patient"))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
    p_batch_id = models.ForeignKey(ProductBatchMapping, on_delete=models.CASCADE, verbose_name=_("Product Batch Mapping"))
    qty = models.IntegerField(default=1,blank=True, null=True,verbose_name="Qty")
    amount = models.DecimalField(max_digits=50, decimal_places=2, verbose_name= ("Amount"))
    created_by = CreatingUserField(related_name = "PatientProductCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "PatientProductUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.product.brand_name

    class Meta:
        verbose_name_plural = "Patient Product"
        db_table = 'bf_patient_product'

'''Patient Product model ends from here'''

'''Patient Pharma Bill model starts from here'''
class PatientPharmaBill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE,verbose_name="Patient Id")
    bill_no = models.CharField(max_length=100, verbose_name=_("Bill Number"))
    total_amount = models.DecimalField(max_digits=50, decimal_places=2, verbose_name= ("Total Amount"))
    discount_amount = models.DecimalField(max_digits=50, decimal_places=2,blank=True, null=True, verbose_name= ("Discount Amount"))
    discount_reason = models.ForeignKey(DiscountReason, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Discount Reason Id")
    coupon = models.ForeignKey(Coupons, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Coupon Id")
    net_payable_amt = models.DecimalField(max_digits=50, decimal_places=2, verbose_name= ("Net Payable Amount"))
    total_amount_received = models.DecimalField(max_digits=50, decimal_places=2, verbose_name= ("Total Amount Received"))
    discount_percentage = models.DecimalField(max_digits=50, decimal_places=2, blank=True, null=True,verbose_name= ("Discount Percentage"))
    payment_type = models.ForeignKey(PaymentType, on_delete=models.CASCADE,verbose_name="Payment Type Id")
    bill_generate_by = models.ForeignKey(User, on_delete=models.CASCADE,verbose_name="Bill Generate By")
    bill_datetime = models.DateTimeField(verbose_name=_("Bill Datetime"))
    created_by = CreatingUserField(related_name = "PatientPharmaBillCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "PatientPharmaBillUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)
    cgst_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    sgst_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    igst_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.patient.name

    class Meta:
        verbose_name_plural = "Patient Pharma Bill"
        db_table = 'bf_patient_pharma_bill'

'''Patient Pharma Bill model ends from here'''

'''Po model starts from here'''
class Po(models.Model):
    order_number = models.CharField(max_length=250, verbose_name=_("Order Number"))
    order_date = models.DateTimeField(verbose_name=_("Order Date"))
    vendor_name = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Vendor Name"))
    ship_address = models.TextField(blank=True, null=True, verbose_name=_("Ship Address"))
    country = models.ForeignKey(Country, on_delete=models.CASCADE,blank=True, null=True,verbose_name="Country Id")
    state = models.ForeignKey(State, on_delete=models.CASCADE,blank=True, null=True,verbose_name="State Id")
    city = models.ForeignKey(City, on_delete=models.CASCADE,blank=True, null=True,verbose_name="City Id")
    pincode = models.IntegerField(blank=True, null=True,verbose_name="Pincode")
    total_amount = models.DecimalField(max_digits=50, decimal_places=2,blank=True, null=True, verbose_name= ("Total Amount"))
    created_by = CreatingUserField(related_name = "PoCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "PoUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.order_number

    class Meta:
        verbose_name_plural = "Po"
        db_table = 'bf_po'

'''Po model ends from here'''

'''Po Product model starts from here'''
class PoProduct(models.Model):
    po = models.ForeignKey(Po, on_delete=models.CASCADE, verbose_name=_("Po"))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
    quantity = models.CharField(max_length=250,blank=True, null=True, verbose_name=_("Quantity"))
    dosage_form = models.CharField(max_length=250,blank=True, null=True, verbose_name=_("Dosage Form"),help_text=_("e.g. 10 Tablet, Injection, Syrup."))
    strength = models.CharField(max_length=250, blank=True, null=True, verbose_name=_("Strength"),help_text=_("e.g. 500 mg, 250 mg/mL."))
    unit_price = models.DecimalField(max_digits=50, decimal_places=2,blank=True, null=True, verbose_name= ("Unit Price"))
    total_price = models.DecimalField(max_digits=50, decimal_places=2,blank=True, null=True, verbose_name= ("Total Price"))
    created_by = CreatingUserField(related_name = "PoProductCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "PoProductUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.product.brand_name

    class Meta:
        verbose_name_plural = "Po Product"
        db_table = 'bf_po_product'

'''Po Product model ends from here'''

'''ProductMatchMapping model starts from here'''
class ProductMatchMapping(models.Model):
    match_type = (
        (u'1', u'Adject'),
        (u'2', u'Near'),
    )
    main_product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Main Product"),related_name="main_product_relationships")
    alt_product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Alt Product"),related_name="alt_product_relationships")
    match = models.CharField(max_length=1, choices=match_type, verbose_name=_("Match"))
    remarks = models.TextField(blank=True, null=True, verbose_name=_("Remarks"))
    created_by = CreatingUserField(related_name = "ProductMatchMappingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductMatchMappingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.main_product.brand_name

    class Meta:
        verbose_name_plural = "Product Match Mapping"
        db_table = 'bf_product_match_mapping'

'''ProductMatchMapping model ends from here'''

'''ProductGenericMapping model starts from here'''
class ProductGenericMapping(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
    generic = models.ForeignKey(Generic, on_delete=models.CASCADE, verbose_name=_("Generic"))
    created_by = CreatingUserField(related_name = "ProductGenericMappingCreatedBy")
    created_date = models.DateTimeField(auto_now_add=True,auto_now=False)
    updated_by = LastUserField(related_name = "ProductGenericMappingUpdatedBy")
    updated_date = models.DateTimeField(auto_now_add=False, auto_now=True)

    def __str__(self):
        return self.product.brand_name

    class Meta:
        verbose_name_plural = "Product Generic Mapping"
        db_table = 'bf_product_generic_mapping'

'''ProductGenericMapping model ends from here'''

'''Credit Notes Model starts from here'''
class CreditNotes(models.Model):
    date = models.DateField(verbose_name=_("Date"))
    bill = models.ForeignKey(PatientPharmaBill, on_delete=models.CASCADE,verbose_name="Bill Id")
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name= ("Refund Amount"))

    def __str__(self):
        return self.bill.patient.name

    class Meta:
        verbose_name_plural = "Credit Notes"
        db_table = 'bf_credit_notes'
'''Credit Notes Models ends here'''

'''Credit Notes Mapping Model starts from here'''
class CreditNotesMapping(models.Model):
    cn = models.ForeignKey(CreditNotes, on_delete=models.CASCADE,verbose_name="Credit Notes")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
    p_batch = models.ForeignKey(ProductBatchMapping, on_delete=models.CASCADE, verbose_name=_("Product Batch Mapping"))
    credit_qty = models.IntegerField(verbose_name="Credit Qty")
    amount = models.DecimalField(default=0.00,max_digits=10, decimal_places=2, verbose_name= ("Amount"))

    def __str__(self):
        return self.cn.bill.patient.name

    class Meta:
        verbose_name_plural = "Credit Notes Mapping"
        db_table = 'bf_credit_notes_mapping'
'''Credit Notes Mapping Models ends here'''

# '''Category Mapping Model Starts from here'''
# class CategoryProductMapping(models.Model):
# product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
# category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name=_("Category"))
#
# def __str__(self):
# return self.product.brand_name
#
# class Meta:
# verbose_name_plural = "Category Product Mapping"
# db_table = 'bf_category_product_mapping'
# '''Category Mapping Model Ends'''

'''Product Molecule Strength unit mapping model starts from here'''
class ProductMoleculeStrUnitMapping(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
    molecule = models.ForeignKey(Molecule, on_delete=models.CASCADE,blank=False, null=False,verbose_name="Molecule")
    strength = models.DecimalField(max_digits=50, decimal_places=3,default=0.00,blank=False, null=False, verbose_name= ("Strength"))
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE,blank=False, null=False,verbose_name="Unit")

    def __str__(self):
        return self.product.brand_name

    class Meta:
        verbose_name_plural = "Product Molecule Str Unit Mapping"
        db_table = 'bf_product_molecule_str_unit_mapping'

'''Product Molecule Strength unit Mapping model ends'''

# '''Molecule Mapping Model Starts from here'''
# class MoleculeProductMapping(models.Model):
# product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("Product"))
# molecule = models.ForeignKey(Molecule, on_delete=models.CASCADE, verbose_name=_("Molecule"))
#
# def __str__(self):
# return self.product.brand_name
#
# class Meta:
# verbose_name_plural = "Molecule Product Mapping"
# db_table = 'bf_molecule_product_mapping'
# '''Molecule Mapping Model Ends'''

'''Category Mapping Model Ends'''