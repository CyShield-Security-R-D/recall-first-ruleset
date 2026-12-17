<?php

namespace App\Form;

use Symfony\Component\Form\AbstractType;
use Symfony\Component\Form\FormBuilderInterface;
use Symfony\Component\OptionsResolver\OptionsResolver;

class TransferType extends AbstractType
{
    public function buildForm(FormBuilderInterface $builder, array $options): void
    {
        $builder->add('amount')->add('recipient');
    }

    public function configureOptions(OptionsResolver $resolver): void
    {
        // ruleid: vygl.php.symfony.form-csrf-disabled
        $resolver->setDefaults([
            'data_class' => Transfer::class,
            'csrf_protection' => false,
        ]);
    }
}

class CommentType extends AbstractType
{
    public function configureOptions(OptionsResolver $resolver): void
    {
        // ok: vygl.php.symfony.form-csrf-disabled
        $resolver->setDefaults([
            'data_class' => Comment::class,
            'csrf_protection' => true,
            'csrf_field_name' => '_token',
        ]);
    }
}
